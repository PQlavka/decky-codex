const R=SP_REACT, h=R.createElement, TAB=19732;
const api=window.__DECKY_SECRET_INTERNALS_DO_NOT_USE_OR_YOU_WILL_BE_FIRED_deckyLoaderAPIInit.connect(3,"Decky Codex");
const shapes={
  mic:"M9 5a3 3 0 0 1 6 0v7a3 3 0 0 1-6 0z M5 11a7 7 0 0 0 14 0 M12 18v4",
  send:"M12 20V4m-7 7 7-7 7 7",stop:"M6 6h12v12H6z",x:"M5 5l14 14M19 5 5 19",
  add:"M5 12h14M12 5v14",back:"M20 12H4m7-7-7 7 7 7",
  history:"M3 11a9 9 0 1 1 2 7M3 5v6h6M12 7v5l3 2",
  settings:"M3 7h3m5 0h10M3 17h10m5 0h3M6 7a2.5 2.5 0 1 0 5 0 2.5 2.5 0 1 0-5 0M13 17a2.5 2.5 0 1 0 5 0 2.5 2.5 0 1 0-5 0",
  trash:"M4 6h16M9 6V3h6v3m-9 0 1 15h10l1-15M10 10v7m4-7v7",
  think:"M12 2v3m7-1-2 3m5 5h-3m0 7-2-2m-5 5v-3m-7 0 2-2m-5-5h3M5 5l2 2",
  write:"M4 20l5-1L21 7l-4-4L5 15zM14 6l4 4",tool:"M4 6l6 6-6 6m9 0h7",
  up:"M6 15l6-6 6 6",down:"M6 9l6 6 6-6",check:"M4 13l5 5L20 6",
  wave:"M3 10v4m4-8v12m5-15v18m5-15v12m4-8v4"
};
function icon(name,size=18){
  const logo=name==="logo";
  return h("svg",{width:size,height:size,viewBox:"0 0 24 24",style:{flexShrink:0,verticalAlign:"middle"},
    fill:logo||name==="stop"?"currentColor":"none",stroke:logo?"none":"currentColor",strokeWidth:1.85,strokeLinecap:"round",strokeLinejoin:"round"},
    h("path",{fillRule:"evenodd",d:logo?"M8.086.457a6.105 6.105 0 013.046-.415c1.333.153 2.521.72 3.564 1.7a.117.117 0 00.107.029c1.408-.346 2.762-.224 4.061.366l.063.03.154.076c1.357.703 2.33 1.77 2.918 3.198.278.679.418 1.388.421 2.126a5.655 5.655 0 01-.18 1.631.167.167 0 00.04.155 5.982 5.982 0 011.578 2.891c.385 1.901-.01 3.615-1.183 5.14l-.182.22a6.063 6.063 0 01-2.934 1.851.162.162 0 00-.108.102c-.255.736-.511 1.364-.987 1.992-1.199 1.582-2.962 2.462-4.948 2.451-1.583-.008-2.986-.587-4.21-1.736a.145.145 0 00-.14-.032c-.518.167-1.04.191-1.604.185a5.924 5.924 0 01-2.595-.622 6.058 6.058 0 01-2.146-1.781c-.203-.269-.404-.522-.551-.821a7.74 7.74 0 01-.495-1.283 6.11 6.11 0 01-.017-3.064.166.166 0 00.008-.074.115.115 0 00-.037-.064 5.958 5.958 0 01-1.38-2.202 5.196 5.196 0 01-.333-1.589 6.915 6.915 0 01.188-2.132c.45-1.484 1.309-2.648 2.577-3.493.282-.188.55-.334.802-.438.286-.12.573-.22.861-.304a.129.129 0 00.087-.087A6.016 6.016 0 015.635 2.31C6.315 1.464 7.132.846 8.086.457zm-.804 7.85a.848.848 0 00-1.473.842l1.694 2.965-1.688 2.848a.849.849 0 001.46.864l1.94-3.272a.849.849 0 00.007-.854l-1.94-3.393zm5.446 6.24a.849.849 0 000 1.695h4.848a.849.849 0 000-1.696h-4.848z":shapes[name]}));
}
const translations={
  read:["Read only", "Только чтение"],
  manual:["On request", "По запросу"],
  autoReview:["Auto review", "Автопроверка"],
  full:["Full access", "Полный доступ"],
  off:["Off", "Отключено"],
  thinking:["Thinking", "Думает"],
  writing:["Writing a reply", "Пишет ответ"],
  running:["Running a tool", "Выполняет действие"],
  recording:["Recording · up to 30 s", "Запись · до 30 с"],
  decoding:["Transcribing", "Распознаёт речь"],
  login:["Sign in to ChatGPT", "Вход в ChatGPT"],
  installing:["Verifying and installing Codex CLI…", "Проверяем и устанавливаем Codex CLI…"],
  downloading:["Downloading Codex CLI · about 200 MB…", "Загрузка Codex CLI · около 200 МБ…"],
  confirmed:["Sign-in confirmed. Saving the session…", "Вход подтверждён. Ждём сохранения сеанса…"],
  starting:["Signed in. Starting Remote Control…", "Вход выполнен. Запускаем Remote Control…"],
  requesting:["Requesting a sign-in code…", "Запрашиваем код входа…"],
  checking:["Checking Codex CLI…", "Проверяем Codex CLI…"],
  openPhone:["Open on your phone", "Откройте на телефоне"],
  qr:["Sign-in page QR code", "QR-код страницы входа"],
  privateCode:["Enter this code only on the OpenAI page. Keep it private.", "Введите этот код только на странице OpenAI. Никому его не сообщайте."],
  missing:["Codex CLI is missing. Retry installation of version 0.180.0?", "Codex CLI пока не установлен. Повторить установку версии 0.180.0?"],
  bundled:["The ZIP includes the package. No sudo required.", "Пакет уже в ZIP. Установка без sudo."],
  size:["About 200 MB. Installs in your home directory without sudo.", "Загрузка около 200 МБ. Установка в домашнюю папку без sudo."],
  install:["Install Codex CLI", "Установить Codex CLI"],
  loginHelp:["Sign in on your phone. Enable device code sign-in in ChatGPT security settings.", "Войдите в ChatGPT с телефона. Разрешите вход по коду устройства в настройках безопасности ChatGPT."],
  signIn:["Sign in with ChatGPT", "Войти через ChatGPT"],
  check:["Check again", "Проверить ещё раз"],
  cancel:["Cancel", "Отменить"],
  back:["Back", "Назад"],
  chats:["Chats", "Чаты"],
  settings:["Settings", "Настройки"],
  history:["History", "История"],
  newChat:["New chat", "Новый чат"],
  deleteChat:["Delete chat", "Удалить чат"],
  permanent:["Delete permanently?", "Удалить навсегда?"],
  deleteHelp:[" — this conversation will be removed from the shared Codex history on this device.", " — диалог будет удалён из общей истории Codex на этом устройстве."],
  remove:["Delete", "Удалить"],
  empty:["No saved chats yet.", "Пока нет сохранённых чатов."],
  checkLogin:["Check sign-in", "Проверить авторизацию"],
  permissions:["Permissions for Decky requests", "Права для запросов из Decky"],
  fullHelp:["Commands will run with full access as deck without confirmation until you change modes or restart the plugin.", "Команды получат полный доступ от имени deck без подтверждений до смены режима или перезапуска плагина."],
  workspace:["Codex can edit files in /home/deck. ", "Codex сможет менять файлы в /home/deck. "],
  review:["A model reviews requests to expand access.", "Запросы на расширение прав оценивает модель."],
  ask:["You review requests to expand access.", "Расширение прав запрашивается у вас."],
  apply:["Apply", "Применить"],
  shortcut:["Voice shortcut · hold for 2 s", "Голосовой вызов · удерживать 2 с"],
  grips:["Hold both upper rear buttons for two seconds.", "Верхние задние кнопки. Держите обе 2 секунды."],
  remote:["Remote Control · device-wide", "Remote Control · весь Steam Deck"],
  service:["Controls the shared Codex service on this device.", "Управляет общей службой Codex на устройстве."],
  enabled:["Enabled", "Включён"],
  disabled:["Disabled", "Отключён"],
  unknown:["Status unknown", "Состояние неизвестно"],
  daemon:["Codex service ", "Служба Codex "],
  startService:["Check and start service", "Проверить и запустить службу"],
  enableRemote:["Enable Remote Control", "Включить Remote Control"],
  enableTitle:["Enable access?", "Включить доступ?"],
  enableHelp:["Allow remote access to Codex through your account.", "Разрешить удалённое управление Codex через вашу учётную запись."],
  enable:["Enable", "Включить"],
  disableRemote:["Disable Remote Control", "Отключить Remote Control"],
  disableTitle:["Disable access?", "Отключить доступ?"],
  disableHelp:["This may interrupt active remote Codex connections.", "Текущие удалённые подключения к Codex могут прерваться."],
  disable:["Disable", "Отключить"],
  refresh:["Refresh", "Обновить"],
  welcome:["How can I help?", "Чем помочь?"],
  hold:[" · hold for 2 s", " · удерживайте 2 с"],
  hint:["Type a request or tap the microphone", "Введите запрос или нажмите микрофон"],
  run:["Run command?", "Выполнить команду?"],
  deny:["Deny", "Отклонить"],
  allow:["Allow once", "Разрешить один раз"],
  external:["Request in another client", "Запрос в другом клиенте"],
  decision:["Approval needed", "Нужно решение"],
  connecting:["Connecting…", "Подключение…"],
  previous:["Previous message", "Предыдущее сообщение"],
  next:["Next message", "Следующее сообщение"],
  listening:["Listening…", "Слушаю…"],
  placeholder:["Ask Codex", "Спросить Codex"],
  stop:["Stop recording", "Завершить запись"],
  record:["Record voice", "Записать голос"],
  send:["Send", "Отправить"],
  dismiss:["Cancel", "Отмена"],
  wait:["Please wait…", "Подождите…"],
  user:["The plugin must run as deck.", "Плагин должен работать от имени deck"],
  cliStart:["Could not start the installed Codex CLI.", "Не удалось запустить установленный Codex CLI."],
  cliStatus:["Could not check sign-in with codex login status.", "Не удалось проверить вход через codex login status."],
  badStep:["Unknown step", "Неизвестный шаг"],
  occupied:["~/.local/bin/codex already exists. Check your CLI installation.", "Путь ~/.local/bin/codex уже занят. Проверьте установку CLI."],
  cliDownload:["Could not download Codex CLI. Check your network and disk space or install the Full ZIP.", "Не удалось скачать Codex CLI. Проверьте сеть и свободное место или установите полный ZIP."],
  checksum:["Codex CLI checksum mismatch. Installation cancelled.", "Контрольная сумма пакета Codex CLI не совпала. Установка отменена."],
  extract:["Could not extract Codex CLI. Check available disk space.", "Ошибка распаковки Codex CLI. Проверьте свободное место."],
  verify:["CLI verification failed.", "Проверка установленного CLI не пройдена."],
  device:["Device sign-in unavailable. Check your network and ChatGPT security settings.", "Вход по коду недоступен. Проверьте сеть и разрешение в настройках безопасности ChatGPT."],
  badUrl:["Unknown sign-in URL", "Неизвестный адрес авторизации"],
  daemonFailed:["CLI installed. Remote Control could not start. Retry in Settings.", "CLI установлен. Служба Remote Control не запустилась. Повторите запуск в настройках."],
  pending:["The CLI has not confirmed sign-in yet. Check your connection or request another code.", "CLI пока не подтвердил вход. Проверьте подключение или запросите новый код."],
  busy:["Wait for the operation to finish.", "Дождитесь окончания операции"],
  badSetting:["Unknown setting", "Неизвестный параметр"],
  controller:["Controller unavailable", "Контроллер недоступен"],
  remoteError:["Remote Control error", "Ошибка Remote Control"],
  noResponse:["No response from Codex", "Нет ответа Codex"],
  untitled:["Chat", "Диалог"],
  notFound:["Chat not found", "Чат не найден"],
  unavailable:["Chat unavailable", "Чат недоступен"],
  active:["A request is running in this chat.", "В чате выполняется запрос"],
  timeout:["Operation timed out", "Истекло время ожидания"],
  noAudio:["No audio. Check the microphone and try a longer phrase.", "Нет звука. Проверьте микрофон и попробуйте записать более длинную фразу."],
  noSpeech:["No speech recognized. Try again.", "Речь не распознана. Попробуйте ещё раз."],
  other:["Wait for the response on the other device.", "Дождитесь ответа на другом устройстве"],
  already:["A request is already running in this chat.", "В этом чате уже выполняется запрос"],
  codexError:["Codex error", "Ошибка Codex"],
  disconnected:["Lost connection to Codex", "Соединение с Codex прервано"],
  model:["Could not open the Vosk model", "Не удалось открыть модель Vosk"],
  voskInit:["Vosk initialization failed", "Ошибка инициализации Vosk"],
  audio:["Audio processing failed", "Ошибка обработки звука"],
  language:["Interface language", "Язык интерфейса"],
  voice:["Dictation language", "Язык диктовки"],
  steam:["Use Steam language", "Как в Steam"],
  follow:["Use interface language", "Как в интерфейсе"],
  loading:["Downloading Whisper · 65 MB…", "Загрузка Whisper · 65 МБ…"],
  downloadFailed:["Whisper download or verification failed. Check your connection and free space.", "Не удалось загрузить или проверить Whisper. Проверьте сеть и свободное место."],
  whisperFailed:["Whisper could not transcribe the audio.", "Whisper не смог распознать речь."],
  retry:["Retry Whisper download", "Повторить загрузку Whisper"],
  ready:["Whisper ready", "Whisper готов"],
};
function locale(language){
  const ru=language==="ru";
  return Object.fromEntries(Object.entries(translations).map(([k,v])=>[k,v[ru?1:0]]));
}
const locales={en:locale("en"),ru:locale("ru")};
const css=`
.dcx{display:flex;flex-direction:column;box-sizing:border-box;min-height:230px;background:transparent;color:inherit;font-size:14px;line-height:1.48;overflow:hidden;isolation:isolate;--muted:#a9aaaf}
.dcx *{box-sizing:border-box}
.dcx .row{display:flex;align-items:center;gap:5px;min-width:0}
.dcx .head{padding:10px 9px;flex:none}
.dcx .body{flex:1;min-height:0;overflow:auto;overscroll-behavior:contain;padding:12px;scrollbar-width:none;overflow-wrap:anywhere}
.dcx .grow{flex:1;min-width:0}
.dcx .muted{color:var(--muted);font-size:12px}
.dcx .btn{font:inherit!important;display:flex!important;align-items:center;justify-content:center;gap:7px;min-width:0!important;min-height:34px!important;box-shadow:none!important;border:none!important;border-radius:10px!important;background:transparent!important;color:inherit!important;padding:7px!important;margin:0!important;width:auto!important;line-height:1.3!important}
.dcx .btn.square{width:34px!important;height:34px!important;flex:none}
.dcx .btn.wide{width:100%!important;margin:5px 0!important;justify-content:flex-start;text-align:left;padding:10px!important;white-space:normal!important}
.dcx .btn.on{background:#293847!important;color:#9bcfff!important}
.dcx .btn.primary{border-radius:50%!important;background:#f4f4f4!important;color:#141414!important}
.dcx .btn.red{background:#482428!important;color:#ffaba9!important}
.dcx .btn:disabled{opacity:.36}
.dcx .btn:hover,.dcx .btn:focus,.dcx .btn.gpfocus,.dcx .msg:focus,.dcx .msg.gpfocus{outline:2px solid #8cc9ff!important;outline-offset:-1px}
.dcx .msg{margin:0 0 15px;white-space:pre-wrap;user-select:text;padding:5px;border-radius:9px}
.dcx .user{background:#ffffff13;margin-left:auto;width:fit-content;max-width:92%;padding:9px 13px;border-radius:16px 16px 4px 16px}
.dcx pre{background:#090a0b;padding:9px;border-radius:8px;font-size:12px;white-space:pre-wrap;overflow-wrap:anywhere}
.dcx .foot{margin:0 9px 10px;padding:7px;border-radius:17px;background:#ffffff12}
.dcx .body::-webkit-scrollbar{display:none}
.dcx .foot .DialogInput_Wrapper{background:none!important;box-shadow:none!important;border:none!important}
.dcx .foot input{opacity:1!important;box-shadow:none!important;border:none!important;caret-color:white!important;-webkit-text-fill-color:white!important;font-size:14px!important;padding:7px!important;color:white!important;background:transparent!important;width:100%!important}
.dcx .foot input:focus::placeholder,.dcx .foot input:not(:placeholder-shown)::placeholder{opacity:0!important}
.dcx .foot input::placeholder{-webkit-text-fill-color:#aab7c6!important}
.dcx .status{margin:5px 12px;color:#c1ceeb;font-size:12px}
.dcx .warning{background:#40252b;color:#ffc2bf;padding:10px;border-radius:10px;overflow-wrap:anywhere}
.dcx .status svg{animation:dcPulse 1s ease-in-out infinite alternate}
.dcx .title{font-weight:bold;font-size:16px}
.dcx .section{font-size:12px;color:#b9bbbf;margin:14px 0 6px}
@keyframes dcPulse{from{opacity:.35}to{opacity:1}}
`;
let requestedLogin=false;
const subscribers=new Set();
let localDraft="",loaded=false;
const editors=new Set();
function edit(value){
  localDraft=value;
  editors.forEach(set=>set(value));
}
let state={messages:[],chats:[],draft:""},queue=Promise.resolve(),timer,unloaded=false,wakeUntil=0;
function update(next){
  state=next;
  subscribers.forEach(fn=>fn(state));
  clearTimeout(timer);
  if(!unloaded && (state.whisper==="loading"||["record","decode","ask","setup"].includes(state.phase))) timer=setTimeout(()=>call("status"),state.phase==="setup"?1100:350);
}
function call(method,...args){
  queue=queue.then(()=>api.call(method,...args)).then(result=>{
    if((result.speechRevision>state.speechRevision && result.phase==="idle") || (result.externalBusy && result.draft && !localDraft) || !loaded || method==="reset" || (method==="history" && (args[0]==="open" || result.active!==state.active)) ||
       (["record","decode"].includes(state.phase) && result.phase==="idle")){
      if(!loaded && localDraft)loaded=true;
      else edit(result.draft||"");
    }
    loaded=true;
    update(result);
    return true;
  }).catch(e=>{ update(Object.assign({},state,{error:String(e)})); return false; });
  return queue;
}
function btn(name,title,fn,disabled=false,extra=""){
  return h(DFL.DialogButton,{title,"aria-label":title,onClick:fn,disabled,className:"btn "+(name?"square ":"wide ")+extra,
    onContextMenu:e=>e.preventDefault()},name?icon(name):title);
}
function text(body){
  return String(body).split("```").map((part,i)=>i%2?h("pre",{key:i},part.trim()):part.split(/(\*\*[^*]+\*\*|`[^`]+`)/g).map((v,j)=>j%2?h(v.startsWith("*")?"strong":"code",{key:j},v.startsWith("*")?v.slice(2,-2):v.slice(1,-1)):v));
}
function Panel({quick}){
  const [s,set]=R.useState(state),[page,show]=R.useState("chat"),[draft,setDraft]=R.useState(localDraft);
  const [confirm,ask]=R.useState(null),[busy,wait]=R.useState(false),[height,resize]=R.useState(null);
  const body=R.useRef(null),root=R.useRef(null),follow=R.useRef(true),owner=R.useRef(false);
  const visible=api.useQuickAccessVisible();
  const idle=s.phase==="idle",rec=s.phase==="record",chat=page==="chat";
  const lang=s.language==="en"||s.language==="ru"?s.language:/^ru(-|$)/i.test(navigator.language)?"ru":"en";
  const voice=s.voice==="en"||s.voice==="ru"?s.voice:lang;
  const L=locales[lang];
  const message=value=>(value||"").replace(/dc:([a-zA-Z]+)/g,(raw,k)=>L[k]||raw);
  const modes={read:L.read,manual:L.manual,auto:L.autoReview,full:L.full};
  const keys={grips:"L4 + R4",off:L.off};
  const activity={think:L.thinking,write:L.writing,tool:L.running,mic:L.recording,wave:L.decoding};
  const preparing=voice==="en" && s.whisper!=="ready";
  R.useEffect(()=>{
    if(voice==="en" && s.setup==="ready" && s.whisper==="missing")call("prepare_voice");
  },[voice,s.setup,s.whisper]);
  function start(){
    if(preparing){if(s.whisper!=="loading")call("prepare_voice");return;}
    owner.current=true;
    call("record",draft,voice);
  }
  function consume(){
    if(!quick||Date.now()>wakeUntil||!visible||!state.phase)return;
    wakeUntil=0;show("chat");ask(null);
    if(state.phase==="idle"&&state.setup==="ready")start();
  }
  R.useEffect(()=>{
    subscribers.add(set);editors.add(setDraft);setDraft(localDraft);
    call("status");
    return ()=>{
      subscribers.delete(set);editors.delete(setDraft);
      if(owner.current)queue.then(()=>{if(state.phase==="record")call("cancel");});
    };
  },[]);
  R.useEffect(()=>{
    if(!rec && s.phase!=="decode")owner.current=false;

  },[s.phase,s.active,s.draft]);
  R.useEffect(()=>{
    if(quick)wakeHandler=consume;
    consume();
    if(visible===false && owner.current && rec)call("cancel");
    return ()=>{if(quick)wakeHandler=null;};
  },[visible,s.phase,draft,voice,s.whisper]);
  R.useEffect(()=>{
    // Steam keeps hidden tabs mounted. Request a code only for a visible panel.
    if(!visible || !idle || requestedLogin || s.setup!=="login" || s.error)return;
    const el=root.current;
    function requestCode(){
      if(requestedLogin||unloaded||!el||!el.offsetHeight||state.phase!=="idle"||state.setup!=="login")return;
      requestedLogin=true;
      call("onboarding","login");
    }
    const observer=new el.ownerDocument.defaultView.ResizeObserver(requestCode);
    observer.observe(el);
    requestCode();
    return ()=>observer.disconnect();
  },[visible,idle,s.setup,s.error]);
  R.useEffect(()=>{
    if(visible && state.setup!=="ready")call("status");
  },[visible]);
  R.useEffect(()=>{
    if(page!=="settings"||!visible||busy)return;
    const id=setInterval(()=>call("status"),4000);
    return ()=>clearInterval(id);
  },[page,visible,busy]);
  R.useEffect(()=>{
    if(!visible||!idle||busy||confirm||(!chat&&page!=="history"))return;
    if(chat&&!s.active)return;
    const refresh=()=>{
      if(unloaded||state.phase!=="idle"||!root.current||!root.current.offsetHeight)return;
      if(chat&&state.active===s.active)call("history","sync",s.active);
      else if(page==="history")call("history","list","");
    };
    const id=setInterval(refresh,10000);
    return ()=>clearInterval(id);
  },[visible,idle,busy,confirm,page,s.active]);
  R.useLayoutEffect(()=>{
    const el=root.current,win=el.ownerDocument.defaultView;
    function fit(){
      const panel=el.closest(".tab_undefined") || el.parentElement.parentElement;
      const bounds=panel.getBoundingClientRect(),top=el.getBoundingClientRect().top;
      if(bounds.height>0)resize(Math.max(180,Math.floor(Math.min(win.innerHeight,bounds.bottom)-top)));
    }
    const parent=el.closest(".tab_undefined") || el.parentElement.parentElement;
    const observer=new win.ResizeObserver(fit);
    observer.observe(parent);
    fit();win.addEventListener("resize",fit);
    const id=setTimeout(fit,320);
    return ()=>{observer.disconnect();clearTimeout(id);win.removeEventListener("resize",fit);};
  },[visible]);
  R.useLayoutEffect(()=>{
    if(body.current && chat && follow.current)body.current.scrollTop=body.current.scrollHeight;
  },[page,s.messages.length,s.answer,s.approval,s.error,s.phase,confirm,height]);
  function back(e){
    if(e && e.stopPropagation)e.stopPropagation();
    if(confirm)ask(null);
    else if(rec||s.phase==="decode")call("cancel");
    else show("chat");
    return true;
  }
  function run(method,args=[],next){
    wait(true);ask(null);
    call(method,...args).then(ok=>{
      wait(false);
      if(ok && next){follow.current=true;show(next);}
    });
  }
  function prompt(title,desc,method,args,action){
    ask({title,desc,method,args,action});
  }
  function jump(direction){
    const box=body.current, top=box.getBoundingClientRect().top;
    const offsets=Array.from(box.querySelectorAll(".msg")).map(el=>el.getBoundingClientRect().top-top-10);
    const dist=direction>0?offsets.find(x=>x>5):offsets.reverse().find(x=>x< -5);
    const step=Math.max(50,box.clientHeight*.8);
    box.scrollTop+=direction*Math.min(step,Math.abs(dist||step));
    follow.current=box.scrollHeight-box.scrollTop-box.clientHeight<10;
  }
  function send(){
    const value=localDraft.trim();
    if(!idle||!value||busy||s.externalBusy)return;
    follow.current=true;
    edit("");
    wait(true);
    call("send",value).then(ok=>{wait(false);if(!ok&&!localDraft)edit(value);});
  }
  const rows=(s.messages||[]).slice();
  if(s.answer)rows.push(["codex",s.answer]);
  const status=rec?"mic":s.phase==="decode"?"wave":s.phase==="ask"&&!s.approval?s.activity:null;
  const setup=s.setup!=="ready" || s.phase==="setup";
  const working=s.phase==="setup";
  const welcome=h("div",{style:{textAlign:"center",padding:"7px 4px"}},
    !s.deviceCode&&icon("logo",42),
    h("div",{className:"title",style:{margin:"8px 0"}},s.deviceCode?L.login:"Decky Codex"),
    !s.deviceCode&&s.cliVersion&&h("div",{className:"muted"},"Codex CLI "+s.cliVersion),
    working&&["install","verify"].includes(s.step)&&h("p",null,s.step==="verify"||s.bundled?L.installing:L.downloading),
    working&&s.step==="confirm"&&h("p",null,L.confirmed),
    working&&s.step==="remote"&&h("p",null,L.starting),
    working&&s.step==="login"&&!s.deviceCode&&h("p",null,L.requesting),
    (!s.setup||(working&&s.step==="check"))&&h("p",null,L.checking),
    s.deviceCode&&h(R.Fragment,null,
      h("div",null,L.openPhone),
      s.qr&&h("img",{src:s.qr,width:125,height:125,alt:L.qr,style:{marginTop:8,borderRadius:6}}),
      h("div",{className:"muted"},s.verifyUrl),
      h("div",{style:{fontSize:24,fontWeight:700,letterSpacing:2,margin:"7px 0"}},s.deviceCode),
      h("div",{className:"muted"},L.privateCode)),
    !working&&s.setup==="missing"&&h(R.Fragment,null,
      h("p",null,L.missing),
      h("p",{className:"muted"},s.bundled?L.bundled:L.size),
      btn(null,L.install,()=>call("onboarding","install"),false,"on")),
    !working&&s.setup==="login"&&h(R.Fragment,null,
      h("p",null,L.loginHelp),
      btn(null,L.signIn,()=>{requestedLogin=true;call("onboarding","login");},false,"on")),
    !working&&s.setup&&btn(null,L.check,()=>call("onboarding","check")),
    working&&s.step!=="check"&&btn(null,L.cancel,()=>call("cancel")));
  const header=h("div",{className:"head row"},
    chat?icon("logo",23):btn("back",L.back,back),
    h("div",{className:"grow title"},chat?"Codex":page==="history"?L.chats:L.settings),
    chat&&btn("history",L.history,()=>run("history",["list",""],"history"),!idle||busy),
    chat&&btn("add",L.newChat,()=>run("reset",[],"chat"),!idle||busy),
    chat&&btn("settings",L.settings,()=>{call("status");show("settings");},!idle||busy));
  const history=s.chats && s.chats.length?s.chats.map(c=>h("div",{className:"row",key:c.id},
    h("div",{className:"grow"},btn(null,c.title||L.untitled,()=>run("history",["open",c.id],"chat"),busy,c.id===s.active?"on":""),
      h("div",{className:"muted"},c.source," · ",new Date(c.time*1000).toLocaleString(lang==="ru"?"ru-RU":"en-US"))),
    btn("trash",L.deleteChat,()=>prompt(L.permanent,(c.title||L.untitled)+L.deleteHelp,"history",["delete",c.id],L.remove),busy,"red"))):L.empty;
  function languages(key,title,automatic){
    return h("div",null,h("div",{className:"section"},title),
      Object.entries({auto:automatic,ru:key==="voice"?"Русский · Vosk":"Русский",en:key==="voice"?"English · Whisper":"English"}).map(([id,label])=>{
        const selected=(s[key]||"auto")===id;
        return h("div",{key:id},btn(null,(selected?"✓  ":"")+label,()=>run("setting",[key,id]),busy,selected?"on":""));
      }));
  }
  const download=voice==="en"&&s.whisper==="error"
    ?h("div",{className:"warning"},L.downloadFailed,btn(null,L.retry,()=>call("prepare_voice")))
    :preparing&&h("div",{className:"muted"},L.loading);
  const settings=h("div",null,
    h("div",{className:"muted"},"Codex CLI "+s.cliVersion+" · "+s.loginMethod),
    languages("language",L.language,L.steam),
    languages("voice",L.voice,L.follow),
    download,voice==="en"&&!preparing&&h("div",{className:"muted"},L.ready),
    btn(null,L.checkLogin,()=>call("onboarding","check"),busy),
    h("div",{className:"section"},L.permissions),
    Object.keys(modes).map(k=>h("div",{key:k},btn(null,(s.mode===k?"✓  ":"")+modes[k],()=>{
      if(k==="read")run("setting",["mode",k]);
      else prompt(modes[k],k==="full"?L.fullHelp:L.workspace+(k==="auto"?L.review:L.ask),"setting",["mode",k],L.apply);
    },busy,s.mode===k?"on":""))),
    h("div",{className:"section"},L.shortcut),
    Object.keys(keys).map(k=>h("div",{key:k},btn(null,(s.hotkey===k?"✓  ":"")+keys[k],()=>run("setting",["hotkey",k]),busy,s.hotkey===k?"on":""))),
    h("div",{className:"muted"},message(s.keyError)||L.grips),
    h("div",{className:"section"},L.remote),
    h("div",{className:"muted"},L.service),
    h("div",{className:"muted"},s.remoteEnabled===true?L.enabled:s.remoteEnabled===false?L.disabled:L.unknown),
    s.remoteEnabled&&s.daemonVersion&&h("div",{className:"muted"},L.daemon+s.daemonVersion),
    s.remoteEnabled&&!s.daemonVersion&&btn(null,L.startService,()=>run("remote",[true]),busy),
    s.remoteEnabled===false&&btn(null,L.enableRemote,()=>prompt(L.enableTitle,L.enableHelp,"remote",[true],L.enable),busy),
    s.remoteEnabled===true&&btn(null,L.disableRemote,()=>prompt(L.disableTitle,L.disableHelp,"remote",[false],L.disable),busy),
    s.remoteEnabled==null&&btn(null,L.refresh,()=>call("status")));
  const transcript=h(R.Fragment,null,s.whisper==="error"&&download,
    !rows.length&&h("div",{style:{textAlign:"center",padding:"18% 0",color:"#c8ccd5"}},icon("logo",40),
      h("div",{className:"title",style:{margin:"14px 0 6px"}},L.welcome),
      h("div",{className:"muted"},s.hotkey && s.hotkey!=="off"?keys[s.hotkey]+L.hold:L.hint)),
    rows.map(([role,value],i)=>h(DFL.Focusable,{key:i,focusable:true,className:"msg "+role,
      onFocus:e=>{if(e.currentTarget)e.currentTarget.scrollIntoView({block:"nearest"});}},
      role==="codex"&&h("div",{className:"row muted",style:{marginBottom:6}},icon("logo",15),"Codex"),text(value))),
    s.approval&&h("div",{className:"warning"},L.run,h("pre",null,[s.approval.cwd,s.approval.reason,s.approval.command].filter(Boolean).join("\n")),
      btn(null,L.deny,()=>call("decide",s.approval.id,false)),btn(null,L.allow,()=>call("decide",s.approval.id,true))));
  const footer=h("div",null,
    h("div",{className:"row status"},status&&icon(status,16),h("span",{className:"grow"},idle&&preparing&&s.whisper==="loading"?L.loading:s.externalBusy?L.external:s.approval?L.decision:activity[status]||modes[s.mode]||L.connecting),
      btn("up",L.previous,()=>jump(-1)),btn("down",L.next,()=>jump(1))),
    h("div",{className:"foot row"},
      h("div",{className:"grow"},h(DFL.TextField,{value:draft,readOnly:!idle,onInput:e=>{if(idle)edit(e.target.value);},onChange:e=>{if(idle)edit(e.target.value);},
        placeholder:draft?"":rec?L.listening:idle?L.placeholder:"",onKeyDown:e=>{if(e.key==="Enter"&&!e.shiftKey&&!e.isComposing){e.preventDefault();e.stopPropagation();send();}}})),
      (idle||rec)&&btn(rec?"stop":"mic",rec?L.stop:L.record,rec?()=>call("stop"):start,busy||(!rec&&preparing),rec?"red":""),
      idle?btn("send",L.send,send,!draft.trim()||busy||s.externalBusy,"primary"):btn(rec?"x":"stop",L.cancel,()=>call("cancel"),busy,"red")));
  return h(DFL.Focusable,{onCancelButton:confirm||!chat||rec||s.phase==="decode"?back:undefined},
    h("style",null,css),h("div",{className:"dcx","data-view":quick?"quick":"plugin",ref:root,style:{height:height||"75vh"}},
    !setup&&!confirm&&header,
    h("div",{key:confirm?"confirm":page,className:"body",ref:body,onScroll:e=>{const el=e.currentTarget;if(chat)follow.current=el.scrollHeight-el.scrollTop-el.clientHeight<20;}},
      setup?welcome:confirm?h("div",null,h("h3",null,confirm.title),h("p",null,confirm.desc),btn(null,L.dismiss,back),btn(null,confirm.action,()=>run(confirm.method,confirm.args),busy,"red")):
      chat?transcript:page==="history"?history:settings,
      busy&&h("div",{className:"muted"},L.wait),
      s.error&&h("div",{className:"warning"},message(s.error),btn(null,L.refresh,()=>call("status")))),
    !setup&&chat&&!confirm&&footer));
}
// Decky appends its complete tab list whenever its length changes. Steam can
// reuse the same array across reloads. Prepare it BEFORE Decky renders either
// the tab strip or the panel list, so React never receives duplicate keys.
function menuSnapshot(){
  const tree=DFL.getGamepadNavigationTrees().find(t=>t.id==="QuickAccess-NA");
  const doc=tree && tree.m_Root.m_element.ownerDocument;
  const anchor=doc && doc.querySelector(".tab_undefined");
  if(!anchor)return null;
  const fiber=node=>node[Object.keys(node).find(k=>k.startsWith("__reactFiber"))];
  let root=fiber(anchor);
  if(!root)return null;
  while(root.return)root=root.return;
  const current=root.stateNode && root.stateNode.current;
  if(!current)return null;
  const arrays=new Set(),live=new Set(),stack=[current];
  while(stack.length){
    const f=stack.pop();
    if(f.child)stack.push(f.child);
    if(f.sibling)stack.push(f.sibling);
    const el=f.stateNode;
    if(el && el.nodeType===1 && el.ownerDocument===doc)live.add(el);
    const tabs=f.memoizedProps && f.memoizedProps.tabs;
    if(Array.isArray(tabs)&&tabs.some(t=>t && t.decky && (t.key===999||t.key===TAB)))arrays.add(tabs);
  }
  return {arrays,live,fiber};
}
function menuKey(el,fiber){
  let f=fiber(el);
  while(f && f.key==null)f=f.return;
  return f && f.key;
}
function prepareMenu(adding){
  try{
    const snapshot=menuSnapshot();
    if(!snapshot)return;
    const {arrays,live,fiber}=snapshot;
    // Legacy duplicate-key renders left unowned buttons and panes behind.
    // Only remove an orphan when React owns a sibling with the identical key.
    const checked=new Set();
    for(const node of live){
      const parent=node.parentElement;
      if(!parent||!live.has(parent)||parent.children.length<2||checked.has(parent))continue;
      const key=menuKey(node,fiber);
      if(key!=="999" && key!==String(TAB))continue;
      if(!arrays.size)continue;
      let f=fiber(parent);
      while(f && !arrays.has(f.memoizedProps && f.memoizedProps.tabs))f=f.return;
      if(!f)continue;
      checked.add(parent);
      const children=Array.from(parent.children);
      if(!children.some(el=>live.has(el)&&menuKey(el,fiber)==="0"))continue;
      for(const old of children){
        if(live.has(old))continue;
        const id=menuKey(old,fiber);
        if(id!=="999" && id!==String(TAB))continue;
        if(children.some(el=>live.has(el)&&menuKey(el,fiber)===id))old.remove();
      }
    }
    for(const tabs of arrays){
      if(Object.isFrozen(tabs))continue;
      for(let i=tabs.length-1;i>=0;i--){
        const tab=tabs[i];
        if(tab && tab.decky && (adding||tab.key===TAB))tabs.splice(i,1);
      }
    }
  }catch(error){console.warn("Decky Codex: menu refresh",error);}
}
let wakeHandler=null;
function refreshStatus(){
  if(!unloaded)call("status");
}
function wake(){
  wakeUntil=Date.now()+3500;
  DFL.Navigation.OpenQuickAccessMenu(TAB);
  setTimeout(()=>{if(wakeHandler)wakeHandler();},300);
}
export default DFL.definePlugin(()=>{
  unloaded=false;
  api.addEventListener("speechReady",refreshStatus);
  api.addEventListener("setupChanged",refreshStatus);
  if(api.tabsHook){
    prepareMenu(true);
    api.tabsHook.add({id:TAB,title:null,icon:icon("logo",22),content:h(Panel,{quick:true})});
    api.addEventListener("wake",wake);
  }
  return {title:h("div",{className:DFL.staticClasses.Title},"Decky Codex"),icon:icon("logo",22),content:h(Panel,{quick:false}),
    onDismount(){
      unloaded=true;clearTimeout(timer);
      api.removeEventListener("wake",wake);
      api.removeEventListener("speechReady",refreshStatus);
      api.removeEventListener("setupChanged",refreshStatus);
      if(api.tabsHook){
        prepareMenu(false);
        api.tabsHook.removeById(TAB);
      }
    }};
});
