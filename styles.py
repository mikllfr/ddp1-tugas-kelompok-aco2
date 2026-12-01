
# ---------------------------------------------------------------
# CSS (tidak boleh ada baris kosong di dalam blok <style>)
# ---------------------------------------------------------------
CSS = """
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200');
html, body, .stApp, [data-testid="stAppViewContainer"] { font-family: 'Plus Jakarta Sans', sans-serif; }
.stApp {
  color: #dde1fa;
  background:
    radial-gradient(600px 600px at 0% 0%, rgba(0,83,219,.20), transparent 70%) fixed,
    radial-gradient(550px 550px at 100% 100%, rgba(194,0,56,.15), transparent 70%) fixed,
    #0e1324;
}
[data-testid="stHeader"] { background: transparent; }
footer { visibility: hidden; }
[data-testid="stMainBlockContainer"], .block-container { max-width: 1040px; padding: 0 1.5rem 3rem; }
.ms {
  font-family: 'Material Symbols Outlined'; font-weight: normal; font-style: normal;
  line-height: 1; letter-spacing: normal; text-transform: none; display: inline-block;
  white-space: nowrap; direction: ltr; font-feature-settings: 'liga'; -webkit-font-smoothing: antialiased;
}
.ay { color: #dde1fa; }
.ay a { text-decoration: none !important; }
[data-testid="stElementContainer"]:has(.ay-nav) { position: sticky; top: 0; z-index: 50; }
.ay-nav {
  display: flex; align-items: center; gap: 16px; height: 80px; margin: 0 -1.5rem; padding: 0 calc(1.5rem + 8px);
  background: rgba(8,13,30,.6); backdrop-filter: blur(40px); box-shadow: 0 1px 12px rgba(0,0,0,.25);
}
.ay-nav .logo {
  width: 36px; height: 36px; border-radius: 12px; display: flex; align-items: center; justify-content: center;
  background: linear-gradient(to top right, #0053db, #c3c0ff); box-shadow: 0 0 20px rgba(79,70,229,.35);
}
.ay-nav .sq { width: 16px; height: 16px; border-radius: 2px; background: #080d1e; transform: rotate(45deg); }
.ay-nav .brand { font-size: 20px; font-weight: 700; letter-spacing: -.01em; color: #fff; user-select: none; }
.hero { display: flex; justify-content: center; padding-top: 40px; margin-bottom: 24px; }
.hwrap { position: relative; display: inline-flex; }
.htitle { font-size: 3.5rem; line-height: 4rem; font-weight: 800; letter-spacing: -.03em; color: #dde1fa; text-align: center; user-select: none; }
.mega {
  position: absolute; top: -24px; right: -96px; width: 80px; height: 80px; border-radius: 16px;
  background: rgba(26,31,48,.6); backdrop-filter: blur(24px); display: flex; align-items: center; justify-content: center;
  box-shadow: 0 20px 25px -5px rgba(0,0,0,.4); transform: rotate(12deg); pointer-events: none;
  animation: ay-pulse 2s cubic-bezier(.4,0,.6,1) infinite;
}
.mega .ms { font-size: 40px; color: #c3c0ff; filter: drop-shadow(0 0 12px rgba(195,192,255,.4)); }
.mdot { position: absolute; top: -4px; right: -4px; width: 12px; height: 12px; border-radius: 9999px; background: #b4c5ff; box-shadow: 0 0 8px #b4c5ff; }
@keyframes ay-pulse { 50% { opacity: .5; } }
@keyframes ay-ping { 75%, 100% { transform: scale(2); opacity: 0; } }
@media (max-width: 760px) { .mega { display: none; } .htitle { font-size: 2.5rem; line-height: 3rem; } }
.st-key-search_box { position: relative; max-width: 680px; margin: 0 auto; }
.st-key-search_box::before {
  content: "search"; font-family: 'Material Symbols Outlined'; font-size: 22px; color: #918fa1;
  position: absolute; left: 22px; top: 50%; transform: translateY(-50%); z-index: 2; pointer-events: none;
}
.st-key-search_box [data-baseweb="input"], .st-key-search_box [data-baseweb="base-input"] {
  background: rgba(22,27,44,.9) !important; border: none !important; border-radius: 9999px !important;
}
.st-key-search_box [data-baseweb="input"] { height: 56px; box-shadow: 0 20px 25px -5px rgba(0,0,0,.4); }
.st-key-search_box [data-baseweb="input"]:focus-within { box-shadow: 0 0 0 2px rgba(195,192,255,.45), 0 0 24px rgba(79,70,229,.35); }
.st-key-search_box input { padding-left: 54px !important; color: #dde1fa !important; font-size: 15px !important; }
.st-key-search_box input::placeholder { color: rgba(145,143,161,.7) !important; }
[data-testid="InputInstructions"] { display: none; }
.st-key-chips { margin-top: 12px; }
.st-key-chips div:has(> button) { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; }
.st-key-chips button {
  border: none !important; border-radius: 9999px !important; padding: 8px 16px !important; box-shadow: none !important;
  background: rgba(26,31,48,.6) !important; color: #c7c4d8 !important;
  font-family: 'Space Grotesk', sans-serif; font-size: 12px; font-weight: 500; letter-spacing: .04em; transition: all .2s;
}
.st-key-chips button:hover { background: rgba(36,41,59,.8) !important; color: #dde1fa !important; }
.st-key-chips button[data-testid="stBaseButton-pillsActive"], .st-key-chips button[aria-checked="true"], .st-key-chips button[aria-pressed="true"] {
  background: #4f46e5 !important; color: #dad7ff !important; box-shadow: 0 4px 6px -1px rgba(0,0,0,.4) !important;
}
.sbar { display: flex; align-items: center; justify-content: space-between; margin-top: 40px; padding-bottom: 8px; color: #918fa1; }
.sl { display: flex; align-items: center; gap: 8px; }
.ping { width: 8px; height: 8px; border-radius: 9999px; background: #c3c0ff; animation: ay-ping 1s cubic-bezier(0,0,.2,1) infinite; }
.lbl { font-family: 'Space Grotesk', sans-serif; font-size: 11px; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; color: #c7c4d8; }
.cnt { font-family: 'Space Grotesk', sans-serif; font-size: 11px; font-weight: 600; letter-spacing: .06em; padding: 2px 8px; border-radius: 9999px; background: #24293b; color: #c3c0ff; }
.sort { display: flex; align-items: center; gap: 4px; font-family: 'Space Grotesk', sans-serif; font-size: 11px; font-weight: 600; letter-spacing: .06em; color: #c7c4d8; }
.sort .ms { font-size: 16px; }
@media (max-width: 640px) { .sort { display: none; } }
.st-key-feed { gap: 20px; }
[class*="st-key-card_"] {
  background: rgba(26,31,48,.75); backdrop-filter: blur(24px); border-radius: 16px; padding: 24px; gap: 0;
  box-shadow: 0 20px 25px -5px rgba(0,0,0,.4), 0 8px 10px -6px rgba(0,0,0,.4); transition: background .3s;
}
[class*="st-key-card_"]:hover { background: rgba(26,31,48,.9); }
.head { display: flex; gap: 16px; align-items: flex-start; width: 100%; }
.banner {
  position: relative; width: 124px; height: 96px; flex-shrink: 0; border-radius: 12px; overflow: hidden;
  display: flex; flex-direction: column; align-items: center; justify-content: center; box-shadow: inset 0 2px 4px rgba(0,0,0,.3);
}
.banner .glow { position: absolute; inset: 0; }
.banner .ms { position: relative; font-size: 32px; }
.banner .bn { position: relative; margin-top: 4px; padding: 0 4px; text-align: center; font-family: 'Space Grotesk', sans-serif; font-size: 12px; font-weight: 700; letter-spacing: .05em; color: #dde1fa; }
.cbody { display: flex; flex-direction: column; gap: 4px; min-width: 0; width: 100%; }
.row { display: flex; align-items: center; gap: 8px; }
.badge { font-family: 'Space Grotesk', sans-serif; font-size: 11px; font-weight: 600; letter-spacing: .06em; padding: 2px 10px; border-radius: 9999px; }
.tag { font-family: 'Space Grotesk', sans-serif; font-size: 11px; font-weight: 600; letter-spacing: .06em; color: #918fa1; }
.ctitle { font-size: 1.5rem; line-height: 2rem; font-weight: 600; letter-spacing: -.015em; color: #dde1fa; margin-top: 2px; }
.csub { font-size: 15px; line-height: 24px; color: #c7c4d8; }
.meta { display: flex; flex-wrap: wrap; gap: 8px 16px; margin-top: 8px; padding-top: 4px; font-size: 13px; line-height: 20px; color: #c7c4d8; }
.mi { display: flex; align-items: center; gap: 6px; }
.mi .ms { font-size: 16px; color: #c3c0ff; }
@media (max-width: 640px) { .head { flex-direction: column; } .banner { width: 100%; } .ctitle { font-size: 1.25rem; line-height: 1.75rem; } }
[class*="st-key-info_"] { display: flex; justify-content: flex-end; }
[class*="st-key-info_"] button { width: 32px; height: 32px; min-height: 32px; padding: 0 !important; border: none !important; border-radius: 9999px !important; box-shadow: none !important; transition: all .2s; }
[class*="st-key-info_"] button[data-testid="stBaseButton-secondary"], [class*="st-key-info_"] button[kind="secondary"] { background: rgba(36,41,59,.6) !important; color: #918fa1 !important; }
[class*="st-key-info_"] button[data-testid="stBaseButton-primary"], [class*="st-key-info_"] button[kind="primary"] { background: rgba(195,192,255,.2) !important; color: #c3c0ff !important; }
[class*="st-key-info_"] button:hover { background: rgba(195,192,255,.3) !important; color: #dde1fa !important; }
.panel { margin-top: 16px; padding: 16px; border-radius: 12px; background: rgba(8,13,30,.8); backdrop-filter: blur(12px); }
.h3 { display: flex; align-items: center; gap: 6px; margin-bottom: 8px; font-family: 'Space Grotesk', sans-serif; font-size: 11px; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; color: rgba(221,225,250,.9); }
.h3 .dot { width: 6px; height: 6px; border-radius: 9999px; }
.panel p { margin: 0; font-size: 15px; line-height: 1.625; color: #c7c4d8; }
.pills { display: flex; flex-wrap: wrap; align-items: center; gap: 12px; margin-top: 16px; padding-top: 8px; }
.pill { display: inline-flex; align-items: center; gap: 6px; padding: 4px 12px; border-radius: 4px; background: rgba(47,52,71,.4); color: #c7c4d8; font-family: 'Space Grotesk', sans-serif; font-size: 11px; font-weight: 600; letter-spacing: .06em; }
.pill .ms { font-size: 14px; }
.acts { display: flex; justify-content: flex-end; align-items: center; gap: 12px; margin-top: 16px; }
.ay a.bell { width: 40px; height: 40px; border-radius: 8px; display: flex; align-items: center; justify-content: center; background: rgba(36,41,59,.9); color: #c7c4d8 !important; box-shadow: 0 1px 2px rgba(0,0,0,.4); transition: all .2s; }
.ay a.bell:hover { background: #2f3447; color: #dde1fa !important; }
.ay a.bell .ms { font-size: 20px; }
.ay a.reg { display: inline-flex; align-items: center; gap: 8px; padding: 10px 20px; border-radius: 8px; background: #c3c0ff; color: #1d00a5 !important; font-family: 'Space Grotesk', sans-serif; font-size: 12px; font-weight: 600; letter-spacing: .04em; box-shadow: 0 4px 6px -1px rgba(0,0,0,.4); transition: all .2s; }
.ay a.reg:hover { background: rgba(195,192,255,.9); }
.ay a.reg .ms { font-size: 18px; }
.st-key-empty_state { align-items: center; text-align: center; padding: 40px; border-radius: 16px; background: rgba(26,31,48,.4); border: 1px solid rgba(70,69,85,.3); backdrop-filter: blur(24px); }
.empty { display: flex; flex-direction: column; align-items: center; text-align: center; }
.empty .ico { width: 64px; height: 64px; border-radius: 16px; background: rgba(36,41,59,.6); display: flex; align-items: center; justify-content: center; margin-bottom: 16px; color: #918fa1; }
.empty .ico .ms { font-size: 32px; }
.empty .et { font-size: 1.25rem; line-height: 1.75rem; font-weight: 600; letter-spacing: -.01em; color: #dde1fa; margin-bottom: 4px; }
.empty .ed { max-width: 448px; font-size: 15px; line-height: 24px; color: #c7c4d8; }
.st-key-reset_btn { display: flex; justify-content: center; }
.st-key-reset_btn button { border: none !important; border-radius: 9999px !important; background: #24293b !important; color: #c3c0ff !important; font-family: 'Space Grotesk', sans-serif; font-weight: 500; }
.st-key-reset_btn button:hover { background: #2f3447 !important; }
.aside { display: flex; align-items: center; justify-content: space-between; margin-top: 24px; color: #918fa1; font-family: 'Space Grotesk', sans-serif; font-size: 11px; font-weight: 600; letter-spacing: .06em; }
.aside .ms { font-size: 16px; }
.aside .a1 { display: flex; align-items: center; gap: 8px; }
.aside .a1 .ms { color: #c3c0ff; }
.aside .a2 { display: flex; align-items: center; gap: 4px; }
"""
