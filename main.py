import asyncio
import shutil
import tempfile
import base64
import json
import os
from pathlib import Path
import signal
import decky

HOME = "/home/deck"
ROOT = Path(decky.DECKY_PLUGIN_DIR)
ENV = dict(HOME=HOME, USER="deck", LOGNAME="deck", LANG="C.UTF-8",
           PATH=HOME + "/.local/bin:/usr/local/bin:/usr/bin:/bin",
           XDG_RUNTIME_DIR="/run/user/1000",
           DBUS_SESSION_BUS_ADDRESS="unix:path=/run/user/1000/bus")
PIPE = asyncio.subprocess.PIPE

async def launch(*args):
    if os.getuid() != 1000:
        raise RuntimeError("dc:user")
    return await asyncio.create_subprocess_exec(*args, cwd=HOME, env=ENV,
        stdin=PIPE, stdout=PIPE, stderr=PIPE, limit=16*1024*1024, start_new_session=True)

async def finish(proc, data=None, timeout=30):
    try:
        return await asyncio.wait_for(proc.communicate(data), timeout)
    finally:
        if proc.returncode is None:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            await proc.wait()

CLIENT = dict(name="decky_codex",title="Decky Codex",version="0.7.0")
LANGUAGES = ("auto", "en", "ru")
WHISPER = {
    "runtime.whl": (
        "09ec167bd4cef10b7255c91f644be02b9da4fdb7cb79a8d6246b310b234bb08d",
        "https://files.pythonhosted.org/packages/68/2d/2069bdfd30004e77a996afce1384ec06a0d703ecb533f9f96193351b20ea/"
        "pywhispercpp-1.5.3-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl"),
    "base.en.bin": (
        "4baf70dd0d7c4247ba2b81fafd9c01005ac77c2f9ef064e00dcf195d0e2fdd2f",
        "https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.en-q5_1.bin"),
}
MODES = {
    "read": ("read-only","on-request","user"),
    "manual": ("workspace-write","on-request","user"),
    "auto": ("workspace-write","on-request","auto_review"),
    "full": ("danger-full-access","never","user"),
}

# Include saved user sessions, including exec. Subagent runs are not separate chats.
SOURCES = ["cli", "vscode", "appServer", "exec", "unknown"]

def visible_chat(t):
    origin = (t.get("originator") or "").lower().replace("_","-")
    return origin not in ("codex-tui","tui") and t.get("source") in SOURCES

def source_label(t):
    origin = t.get("originator") or ""
    if origin == "decky_codex":
        return "Decky"
    if "ios" in origin:
        return "iPhone / iPad"
    if "android" in origin:
        return "Android"
    if "remote" in origin:
        return "Remote"
    if t["source"] == "exec":
        return "Codex exec"
    return origin or "Codex"

def active_turn(t):
    return (t.get("status", {}).get("type") == "active" or
            bool(t.get("turns") and t["turns"][-1].get("status") == "inProgress"))

class Plugin:
    async def _main(self):
        self.state = dict(phase="idle", speechRevision=0, draft="", question="", answer="", error="")
        self.thread = None
        self.job = None
        self.release = asyncio.Event()

        self.path = Path(decky.DECKY_PLUGIN_SETTINGS_DIR)/"preferences.json"
        try:
            prefs = json.loads(self.path.read_text())
        except (ValueError,OSError):
            prefs = {}
        self.voice_cache = Path(decky.DECKY_PLUGIN_RUNTIME_DIR) / "whisper"
        self.download = None
        self.state["whisper"] = "missing"
        for key in ("language", "voice"):
            value = prefs.get(key)
            self.state[key] = value if value in LANGUAGES else "auto"
        mode = prefs.get("mode")
        key = prefs.get("hotkey","grips")
        self.state.update(messages=[],chats=[],active=None,mode=mode if mode in ("manual","auto") else "read",
                          hotkey="off" if key=="off" else "grips",keyError="",remoteEnabled=self._remote_enabled())
        self.fd = self.retry = self.pending = None
        self._watch()
        if key in ("r4","l4","y"):
            self._save()

        self.state.update(setup="checking",cliVersion="",loginMethod="",bundled=(ROOT/"vendor/codex-package-x86_64-unknown-linux-musl.tar.gz").is_file())
        # Do not block Decky's plugin startup while downloading or extracting.
        self.state.update(phase="setup",step="check")
        self.job=asyncio.create_task(self._run(self._first_start))

    async def _first_start(self):
        await self._check_cli()
        if self.state["setup"]=="missing":
            self.state["step"]="install"
            await self._install_cli()
        await self._restore_remote()

    async def _check_cli(self):
        self.cli = shutil.which("codex", path=ENV["PATH"])
        self.state.update(cliVersion="",setup="missing",loginMethod="")
        if not self.cli:
            return
        self.state["setup"]="broken"
        proc=await launch(self.cli,"--version")
        out,_=await finish(proc,timeout=12)
        if proc.returncode or not out.startswith(b"codex-cli "):
            raise RuntimeError("dc:cliStart")
        self.state["cliVersion"]=out.decode().strip().split()[-1]
        method=await self._login_status()
        self.state.update(setup="ready" if method else "login",loginMethod=method)

    async def _login_status(self):
        proc=await launch(self.cli,"login","status")
        out,err=await finish(proc,timeout=10)
        if proc.returncode==0:
            return "ChatGPT" if b"chatgpt" in (out+err).lower() else "Codex CLI"
        if b"not logged in" in (out+err).lower():
            return ""
        raise RuntimeError("dc:cliStatus")

    async def _recheck(self):
        await self._check_cli()
        await self._restore_remote()

    async def onboarding(self, action):
        if self.state["phase"]!="idle":
            return dict(self.state)
        jobs={"check":self._recheck,"install":self._install_cli,"login":self._device_login}
        if action not in jobs:
            raise ValueError("dc:badStep")
        self.state.update(phase="setup",step=action,error="")
        self.job=asyncio.create_task(self._run(jobs[action]))
        return dict(self.state)

    async def _install_cli(self):
        await self._check_cli()
        if self.cli:
            return
        target=Path(HOME)/".local/bin/codex"
        if target.is_symlink() or target.exists():
            raise RuntimeError("dc:occupied")
        store=Path(HOME)/".local/share/decky-codex"
        store.mkdir(parents=True,exist_ok=True)
        target.parent.mkdir(parents=True,exist_ok=True)
        asset="codex-package-x86_64-unknown-linux-musl.tar.gz"
        digest="2cb8bcc392ab7d5a18e767bbd7350fbd88d499ada25d6ba7baaf33dc10b70cb2"
        with tempfile.TemporaryDirectory(dir=store) as tmp:
            archive=ROOT/"vendor"/asset
            if not archive.is_file():
                archive=Path(tmp)/asset
                urls=["https://releases.openai.com/codex/releases/0.180.0/",
                      "https://github.com/openai/codex/releases/download/rust-v0.180.0/"]
                for base in urls:
                    proc=await launch("/usr/bin/curl","-q","-4","--proto","=https","--proto-redir","=https",
                        "-fsSL","--connect-timeout","15","--max-time","900","--max-filesize","199672769",
                        "--speed-time","45","--speed-limit","1024","-o",str(archive),base+asset)
                    _,err=await finish(proc,timeout=920)
                    if proc.returncode==0:
                        break
                else:
                    raise RuntimeError("dc:cliDownload")
            self.state["step"]="verify"
            proc=await launch("/usr/bin/sha256sum",str(archive))
            out,_=await finish(proc,timeout=90)
            if proc.returncode or not out.startswith(digest.encode()+b" "):
                raise RuntimeError("dc:checksum")
            folder=Path(tmp)/"package"
            folder.mkdir()
            proc=await launch("/usr/bin/tar","--no-same-owner","-xzf",str(archive),"-C",str(folder))
            await finish(proc,timeout=180)
            if proc.returncode:
                raise RuntimeError("dc:extract")
            for name in ("bin/codex","bin/codex-code-mode-host","bin/codex-exec-server","codex-path/rg","codex-resources/bwrap"):
                (folder/name).chmod(0o755)
            proc=await launch(str(folder/"bin/codex"),"--version")
            out,_=await finish(proc)
            if proc.returncode or out.strip()!=b"codex-cli 0.180.0":
                raise RuntimeError("dc:verify")
            # Keep the entire standalone package together. Never replace an existing CLI.
            release=store/("0.180.0-"+Path(tmp).name)
            folder.rename(release)
            try:
                target.symlink_to(release/"bin/codex")
            except OSError:
                release.rename(folder)
                raise
        await self._check_cli()

    async def _device_login(self):
        await self._check_cli()
        if self.state["setup"]!="login":
            await self._restore_remote()
            return
        proc=await launch(self.cli,"app-server","--stdio")
        drain=asyncio.create_task(proc.stderr.read())
        try:
            await asyncio.wait_for(self._rpc(proc,1,"initialize",clientInfo=CLIENT),15)
            proc.stdin.write(b'{"method":"initialized","params":{}}\n')
            try:
                info=await asyncio.wait_for(self._rpc(proc,2,"account/login/start",type="chatgptDeviceCode"),60)
            except RuntimeError:
                raise RuntimeError("dc:device")
            url=info["verificationUrl"]
            if not url.startswith(("https://auth.openai.com/","https://chatgpt.com/")):
                raise RuntimeError("dc:badUrl")
            self.state.update(verifyUrl=url,deviceCode=info["userCode"])
            if Path("/usr/bin/qrencode").is_file():
                qr=await launch("/usr/bin/qrencode","-s","5","-o","-",url)
                image,_=await finish(qr,timeout=5)
                if qr.returncode==0:
                    self.state["qr"]="data:image/png;base64,"+base64.b64encode(image).decode()
            method=await asyncio.wait_for(self._wait_login(proc,info["loginId"]),900)
        finally:
            for k in ("verifyUrl","deviceCode","qr"):
                self.state.pop(k,None)
            proc.stdin.close()
            try:
                await asyncio.wait_for(proc.wait(),2)
            except asyncio.TimeoutError:
                proc.kill()
                await proc.wait()
            drain.cancel()
        self.state.update(setup="ready",loginMethod=method,error="")
        await self._restore_remote()

    async def _restore_remote(self):
        if self.state["setup"]!="ready" or not self._remote_enabled():
            return
        self.state["step"]="remote"
        await self._start_daemon()

    async def _start_daemon(self):
        proc=await launch(self.cli,"app-server","daemon","start")
        await finish(proc,timeout=180)
        if not proc.returncode:
            check=await launch(self.cli,"app-server","daemon","version")
            out,_=await finish(check,timeout=15)
            if not check.returncode:
                info=json.loads(out)
                if info.get("status")=="running" and info.get("managedCodexVersion"):
                    self.state["daemonVersion"]=info["managedCodexVersion"]
                    return
        raise RuntimeError("dc:daemonFailed")

    async def _login_event(self,proc,login_id):
        while line:=await proc.stdout.readline():
            msg=json.loads(line)
            params=msg.get("params") or {}
            if msg.get("method")=="account/login/completed" and params.get("loginId") in (None,login_id):
                return bool(params.get("success"))
        return False

    async def _wait_login(self,proc,login_id):
        # The notification and credentials can become visible in either order.
        event=asyncio.create_task(self._login_event(proc,login_id))
        deadline=None
        loop=asyncio.get_running_loop()
        try:
            while True:
                if deadline is None:
                    done,_=await asyncio.wait([event],timeout=2)
                    if done:
                        accepted=event.result()
                        deadline=loop.time()+(60 if accepted else 12)
                        if accepted:
                            self.state["step"]="confirm"
                            for key in ("deviceCode","verifyUrl","qr"):
                                self.state.pop(key,None)
                else:
                    await asyncio.sleep(1)
                try:
                    method=await self._login_status()
                except (RuntimeError,asyncio.TimeoutError):
                    method=""
                if method:
                    return method
                if deadline is not None and loop.time()>=deadline:
                    raise RuntimeError("dc:pending")
        finally:
            event.cancel()
            await asyncio.gather(event,return_exceptions=True)

    def _save(self):
        temp = self.path.with_suffix(".tmp")
        temp.write_text(json.dumps({k:self.state[k] for k in ("hotkey","mode","language","voice")}))
        temp.replace(self.path)

    async def setting(self, key, value):
        if self.state["phase"] != "idle":
            raise RuntimeError("dc:busy")
        allowed = {"hotkey":("grips","off"), "mode":tuple(MODES), "language":LANGUAGES, "voice":LANGUAGES}
        if key not in allowed or value not in allowed[key]:
            raise ValueError("dc:badSetting")
        self.state[key] = value
        self._save()
        if key == "hotkey":
            self.state["keyError"] = ""
            self._watch()
        return dict(self.state)

    def _watch(self):
        self._close_pad()
        self.since = None
        self.fired = False
        if self.state["hotkey"] == "off":
            return
        for path in Path("/sys/class/hidraw").glob("hidraw*"):
            device = (path/"device").resolve()
            if "28DE:1205." in device.name and device.parent.name.endswith(":1.2"):
                try:
                    self.fd = os.open("/dev/"+path.name, os.O_RDONLY | os.O_NONBLOCK)
                    asyncio.get_running_loop().add_reader(self.fd, self._read_pad)
                    self.state["keyError"] = ""
                    return
                except OSError:
                    self._close_pad()
        self.state["keyError"] = "dc:controller"
        self.retry = asyncio.get_running_loop().call_later(10,self._watch)

    def _close_pad(self):
        if self.retry:
            self.retry.cancel()
            self.retry = None
        if self.fd is not None:
            asyncio.get_running_loop().remove_reader(self.fd)
            os.close(self.fd)
            self.fd = None

    def _read_pad(self):
        try:
            data = os.read(self.fd, 64)
            if not data:
                raise OSError()
        except BlockingIOError:
            return
        except OSError:
            self._close_pad()
            self.retry = asyncio.get_running_loop().call_later(2,self._watch)
            return
        if len(data)<14 or data[:3]!=b"\x01\x00\x09":
            return
        # Upper rear paddles L4 and R4, byte 13 bits 1 and 2.
        now = asyncio.get_running_loop().time()
        if data[13] & 6 != 6:
            self.since = None
            self.fired = False
        elif self.since is None:
            self.since = now
        elif not self.fired and now-self.since>=2:
            self.fired = True
            asyncio.create_task(decky.emit("wake"))

    def _remote_enabled(self):
        try:
            settings=json.loads((Path(HOME)/".codex/app-server-daemon/settings.json").read_text())
            return settings.get("remoteControlEnabled",False)
        except FileNotFoundError:
            return False
        except (OSError,ValueError):
            return None

    async def remote(self, enable):
        if type(enable) is not bool:
            raise ValueError()
        cmd = "enable-remote-control" if enable else "disable-remote-control"
        proc = await launch(self.cli,"app-server","daemon",cmd)
        _,err = await finish(proc,timeout=45)
        if proc.returncode:
            raise RuntimeError(err.decode(errors="replace")[-200:] or "dc:remoteError")
        if enable:
            await self._start_daemon()
        else:
            self.state.pop("daemonVersion",None)
        self.state["remoteEnabled"] = self._remote_enabled()
        return dict(self.state)

    async def _rpc(self, proc, key, method, **params):
        proc.stdin.write(json.dumps(dict(id=key,method=method,params=params)).encode()+b"\n")
        while line := await proc.stdout.readline():
            msg = json.loads(line)
            if msg.get("id") == key:
                if "error" in msg:
                    raise RuntimeError(msg["error"]["message"])
                return msg["result"]
        raise RuntimeError("dc:noResponse")

    async def _live_thread(self, ident, include_turns):
        # A separate stdio process sees saved history but cannot see a running remote turn.
        socket = Path(HOME)/".codex/app-server-control/app-server-control.sock"
        if not socket.exists():
            return None
        try:
            import aiohttp
            async def read():
                connector = aiohttp.UnixConnector(path=str(socket))
                async with aiohttp.ClientSession(connector=connector) as session:
                    async with session.ws_connect("http://localhost/", max_msg_size=16777216) as ws:
                        async def request(key, method, params):
                            await ws.send_json(dict(id=key,method=method,params=params))
                            while True:
                                msg=await ws.receive_json()
                                if msg.get("id")==key:
                                    return msg.get("result") or {}
                        await request(1,"initialize",dict(clientInfo=CLIENT))
                        await ws.send_json(dict(method="initialized",params={}))
                        result=await request(2,"thread/read",dict(threadId=ident,includeTurns=include_turns))
                        thread=result.get("thread")
                        if thread and thread["id"]==ident:
                            return thread
            return await asyncio.wait_for(read(),4)
        except (ImportError,OSError,asyncio.TimeoutError,ValueError,TypeError):
            return None
        except aiohttp.ClientError:
            return None

    async def history(self, action="list", ident=""):
        if self.state["phase"]!="idle":
            raise RuntimeError("dc:busy")
        self.state["phase"]="history"
        try:
            await asyncio.wait_for(self._history(action,ident),45)
        finally:
            self.state["phase"]="idle"
        return dict(self.state)

    async def _history(self, action, ident):
        proc = await launch(self.cli,"app-server","--stdio")
        drain = asyncio.create_task(proc.stderr.read())
        try:
            await self._rpc(proc,1,"initialize",clientInfo=CLIENT)
            proc.stdin.write(b'{"method":"initialized","params":{}}\n')
            if action=="list":
                cursor = None
                chats = []
                while True:
                    page = await self._rpc(proc,2,"thread/list",limit=100,cursor=cursor,sourceKinds=SOURCES,sortKey="updated_at")
                    for t in page["data"]:
                        if visible_chat(t):
                            chats.append(dict(id=t["id"],source=source_label(t),title=(t.get("name") or t["preview"] or "")[:100],time=t["updatedAt"]))
                    cursor = page.get("nextCursor")
                    if not cursor:
                        break
                self.state["chats"]=chats
                return
            sync = action=="sync" and ident==self.thread and bool(ident)
            listed = action in ("open","delete") and any(c["id"]==ident for c in self.state["chats"])
            if not (sync or listed):
                raise ValueError("dc:notFound")
            t=await self._live_thread(ident,True)
            if not t:
                t=(await self._rpc(proc,3,"thread/read",threadId=ident,includeTurns=True))["thread"]
            if not visible_chat(t) or t["id"]!=ident:
                raise ValueError("dc:unavailable")
            if action=="delete":
                if active_turn(t):
                    raise RuntimeError("dc:active")
                await self._rpc(proc,4,"thread/delete",threadId=ident)
                self.state["chats"]=[c for c in self.state["chats"] if c["id"]!=ident]
                if self.thread==ident:
                    self._clear()
                return
            rows=[]
            for turn in t["turns"]:
                for item in turn["items"]:
                    if item["type"]=="userMessage":
                        rows.append(["user","\n".join(c.get("text","") for c in item["content"])])
                    elif item["type"]=="agentMessage":
                        rows.append(["codex",item["text"]])
            if action=="open":
                self._clear()
                self.thread=ident
            self.state.update(messages=rows,active=ident,externalBusy=active_turn(t))
        finally:
            proc.stdin.close()
            try:
                await asyncio.wait_for(proc.wait(),2)
            except asyncio.TimeoutError:
                proc.kill()
                await proc.wait()
            drain.cancel()

    def _clear(self):
        self.thread = None
        self.state.update(question="",answer="",draft="",error="",messages=[],active=None,externalBusy=False)

    async def status(self):
        self.state["remoteEnabled"] = self._remote_enabled()
        return dict(self.state)

    async def _run(self, action, *args):
        try:
            await action(*args)
        except asyncio.TimeoutError:
            self.state["error"] = "dc:timeout"
        except Exception as exc:
            self.state["error"] = str(exc)[:400]
        finally:
            setup=self.state["phase"]=="setup"
            self.state["phase"] = "idle"
            if setup:
                try:
                    await decky.emit("setupChanged")
                except Exception:
                    pass  # The panel also polls during setup.
            if action==self._listen:
                self.state["speechRevision"]+=1
                try:
                    await decky.emit("speechReady")
                except Exception:
                    pass  # The panel also polls if the event transport is unavailable.

    async def prepare_voice(self):
        if self.state["whisper"] in ("missing", "error"):
            self.state["whisper"] = "loading"
            self.download = asyncio.create_task(self._prepare_whisper())
        return dict(self.state)

    async def _verified(self, path, checksum):
        if not path.is_file():
            return False
        proc = await launch("/usr/bin/sha256sum", str(path))
        out, _ = await finish(proc)
        return proc.returncode == 0 and out.split()[0] == checksum.encode()

    async def _prepare_whisper(self):
        try:
            self.voice_cache.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=self.voice_cache) as tmp:
                for name, (checksum, url) in WHISPER.items():
                    target = self.voice_cache / name
                    if await self._verified(target, checksum):
                        continue
                    part = Path(tmp) / name
                    proc = await launch("/usr/bin/curl", "-q", "-4", "--proto", "=https",
                                        "--proto-redir", "=https", "-fsSL", "--retry", "2",
                                        "--connect-timeout", "15", "--max-time", "300",
                                        "-o", str(part), url)
                    await finish(proc, timeout=920)
                    if proc.returncode or not await self._verified(part, checksum):
                        raise RuntimeError("dc:downloadFailed")
                    part.replace(target)
            self.state["whisper"] = "ready"
        except Exception:
            self.state["whisper"] = "error"

    async def record(self, draft="", voice="ru"):
        if voice not in ("ru", "en"):
            raise ValueError("dc:badSetting")
        if voice == "en" and self.state["whisper"] != "ready":
            return await self.prepare_voice()
        if self.state["phase"] == "idle":
            self.release.clear()
            self.state.update(phase="record", draft=draft, error="")
            self.job = asyncio.create_task(self._run(self._listen, voice))
        return dict(self.state)

    async def stop(self):
        self.release.set()
        if self.state["phase"]=="record":
            self.state["phase"]="decode"
        return dict(self.state)

    async def _listen(self, voice):
        mic = await launch("/usr/bin/pw-record", "--raw", "--rate=16000",
                           "--channels=1", "--format=s16", "-")
        capture = asyncio.create_task(finish(mic, timeout=35))
        release = asyncio.create_task(self.release.wait())
        try:
            await asyncio.wait([capture, release], timeout=30,
                               return_when=asyncio.FIRST_COMPLETED)
            if mic.returncode is None:
                try:
                    mic.terminate()
                except ProcessLookupError:
                    pass
            pcm, err = await capture
        finally:
            release.cancel()
            if mic.returncode is None:
                try:
                    mic.kill()
                except ProcessLookupError:
                    pass
            await asyncio.gather(capture, release, return_exceptions=True)
        if len(pcm) < 6400:
            raise RuntimeError(err.decode(errors="replace")[:200] or "dc:noAudio")
        self.state["phase"] = "decode"
        args = [voice]
        if voice == "en":
            args.extend([str(self.voice_cache), WHISPER["runtime.whl"][0]])
        proc = await launch("/usr/bin/python3", "-I", str(ROOT / "speech.py"), *args)
        out, err = await finish(proc, pcm)
        if proc.returncode:
            if voice == "en":
                self.state["whisper"] = "error"
                raise RuntimeError("dc:whisperFailed")
            raise RuntimeError("Vosk: " + err.decode(errors="replace")[-280:])
        text = out.decode().strip()
        if not text:
            raise RuntimeError("dc:noSpeech")

        self.state["draft"] = text

    async def send(self, text):
        if self.thread and self.state["phase"]=="idle":
            live=await self._live_thread(self.thread,False)
            if live:
                self.state["externalBusy"]=active_turn(live)
        if self.state.get("externalBusy"):
            raise RuntimeError("dc:other")
        if self.state.get("setup")=="ready" and self.state["phase"] == "idle" and text.strip():
            self.state["messages"].append(["user",text.strip()])
            self.state.update(phase="ask",activity="think", error="", question=text.strip(), answer="", draft="")
            self.proc = self.turn = None
            self.pending = None
            self.job = asyncio.create_task(self._run(self._ask))
        return dict(self.state)

    def _write(self, **msg):
        self.proc.stdin.write(json.dumps(msg).encode() + b"\n")

    async def decide(self, request, allow):
        if self.pending is not None and request == self.pending:
            self._write(id=request, result={"decision":"accept" if allow else "decline"})
            self.pending = None
            self.state.pop("approval", None)
        return dict(self.state)

    async def _ask(self):
        self.proc = await launch(self.cli, "app-server", "--stdio")
        proc = self.proc
        async def drain():
            while await proc.stderr.read(8192):
                pass
        logger = asyncio.create_task(drain())
        try:
            await asyncio.wait_for(self._session(), 600)
        finally:
            if self.state["answer"]:
                self.state["messages"].append(["codex",self.state["answer"]])
                self.state["answer"] = ""
            self.pending = None
            self.state.pop("approval", None)
            proc.stdin.close()
            try:
                await asyncio.wait_for(proc.wait(), 2)
            except asyncio.TimeoutError:
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                await proc.wait()
            logger.cancel()
            await asyncio.gather(logger, return_exceptions=True)
            self.proc = self.turn = None

    async def _session(self):
        self._write(id=1, method="initialize", params={
            "clientInfo":CLIENT,
            "capabilities":{"experimentalApi":False}})
        messages = {}
        while line := await self.proc.stdout.readline():
            msg = json.loads(line)
            method = msg.get("method")
            p = msg.get("params", {})
            key = msg.get("id")
            if not method:
                if "error" in msg:
                    raise RuntimeError(msg["error"]["message"])
                if key == 1:
                    self._write(method="initialized", params={})
                    sandbox,policy,review = MODES[self.state["mode"]]
                    options = dict(cwd=HOME, sandbox=sandbox, approvalPolicy=policy, approvalsReviewer=review)
                    if self.thread:
                        options["threadId"] = self.thread
                        options.pop("cwd")
                    self._write(id=2, method="thread/resume" if self.thread else "thread/start", params=options)
                elif key == 2:
                    resumed = msg["result"]["thread"]
                    if self.thread and active_turn(resumed):
                        self.state["externalBusy"] = True
                        self.state["draft"] = self.state["question"]
                        self.state["messages"].pop()
                        raise RuntimeError("dc:already")
                    self.thread = resumed["id"]
                    self.state["active"]=self.thread
                    self._write(id=3, method="turn/start", params={"threadId":self.thread,
                        "input":[{"type":"text","text":self.state["question"]}]})
                elif key == 3:
                    self.turn = msg["result"]["turn"]["id"]
                continue
            if key is not None:
                if method == "item/commandExecution/requestApproval" and p.get("command") and self.pending is None:
                    self.pending = key
                    self.state["approval"] = dict(id=key, command=p["command"], reason=p.get("reason"), cwd=p.get("cwd"))
                elif method in ("item/commandExecution/requestApproval","item/fileChange/requestApproval"):
                    self._write(id=key, result={"decision":"decline"})
                else:
                    self._write(id=key, error={"code":-32601,"message":"Unsupported request"})
                continue
            if p.get("threadId") != self.thread:
                continue
            if method == "item/started":
                self.state["activity"] = {"agentMessage":"write","commandExecution":"tool","fileChange":"tool"}.get(p["item"]["type"],"think")
                continue
            if method == "item/agentMessage/delta":
                self.state["activity"]="write"
                item = p["itemId"]
                messages[item] = messages.get(item,"") + p["delta"]
            elif method == "item/completed" and p["item"]["type"] == "agentMessage":
                messages[p["item"]["id"]] = p["item"]["text"]
            elif method == "turn/completed":
                turn = p["turn"]
                if turn["status"] == "failed":
                    raise RuntimeError((turn.get("error") or {}).get("message","dc:codexError"))
                if turn["status"] == "completed":
                    self.state["draft"] = ""
                return
            else:
                continue
            self.state["answer"] = "\n\n".join(messages.values())
        raise RuntimeError("dc:disconnected")

    async def cancel(self):
        job = self.job
        if job and not job.done():
            if self.state["phase"] == "ask" and self.proc and self.turn:
                self._write(id=4, method="turn/interrupt", params={"threadId":self.thread,"turnId":self.turn})
                await asyncio.wait([job], timeout=3)
            if not job.done():
                job.cancel()
                await asyncio.gather(job, return_exceptions=True)
            if self.job is job:
                self.state["phase"] = "idle"
        return dict(self.state)

    async def reset(self):
        if self.state["phase"] == "idle":
            self._clear()
        return dict(self.state)

    async def _unload(self):
        self._close_pad()
        if self.download and not self.download.done():
            self.download.cancel()
            await asyncio.gather(self.download, return_exceptions=True)
        await self.cancel()
