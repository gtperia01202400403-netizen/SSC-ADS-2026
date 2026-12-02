"""Shared look and feel for the Student Stress Check app.

The visual language (botanical palette, frosted cards, top navigation bar, swaying tree and
always-on floating particles) follows the student_stress_check_dashboard.html design reference.
All pages get it through the router in app.py, which calls inject_css(), render_particles() and
render_topnav() once per run.
"""
import base64
import html
import random

import streamlit as st

# --------------------------------------------------------------------------------------
# Stylesheet
# --------------------------------------------------------------------------------------
CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=block');

:root {
  --primary: #254E3B; --on-primary: #FFFFFF; --primary-container: #3D6652;
  --on-primary-container: #B5E2C9; --secondary: #97472E; --secondary-container: #FFDBD0;
  --on-secondary-container: #772F18; --tertiary-container: #CCE5FF; --on-tertiary-container: #0C334D;
  --surface: #F4FBF6; --surface-lowest: #FFFFFF; --surface-low: #EFF5F0; --surface-container: #E9F0EA;
  --surface-high: #E3EAE5; --surface-highest: #DDE4DF; --on-surface: #161D1A;
  --on-surface-variant: #414944; --outline-variant: #C1C8C2;
  --card-border: rgba(37, 78, 59, 0.08);
}

/* ---- Fonts ---------------------------------------------------------------------- */
html, body, .stApp, [data-testid="stAppViewContainer"] { font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif; }
.stApp :where(p, h1, h2, h3, h4, h5, h6, li, label, span, div, a, button, input, textarea, summary):not(.material-symbols-outlined):not([data-testid="stIconMaterial"]) {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}
.material-symbols-outlined {
  font-family: 'Material Symbols Outlined'; font-weight: normal; font-style: normal;
  font-size: 20px; line-height: 1; display: inline-block; white-space: nowrap;
  direction: ltr; vertical-align: middle; font-feature-settings: 'liga'; -webkit-font-smoothing: antialiased;
}

/* ---- Atmosphere: gradient backdrop and always-on botanical particles ------------ */
html { background: radial-gradient(circle at 50% 15%, #F8FCF9 0%, #EDF5EF 58%, #E4EFE7 100%) fixed; min-height: 100vh; }
body { background: transparent; }
.stApp { background: transparent !important; position: relative; isolation: isolate; }
[data-testid="stAppViewContainer"], [data-testid="stMain"], [data-testid="stBottom"],
[data-testid="stBottomBlockContainer"] { background: transparent !important; }
[data-testid="stMain"] { position: relative; z-index: 1; }
header[data-testid="stHeader"], [data-testid="stDecoration"] { display: none !important; }
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="collapsedControl"] { display: none !important; }
.st-key-ssc_fx { position: fixed !important; inset: 0 !important; width: 100vw !important; height: 100vh !important;
  margin: 0 !important; padding: 0 !important; overflow: hidden !important; pointer-events: none !important; z-index: -1 !important; }
.st-key-ssc_fx > div { pointer-events: none !important; }
.ssc-spore { position: absolute; bottom: -24px; border-radius: 50%; background: rgba(61, 102, 82, 0.25);
  pointer-events: none; animation: sscFloat linear infinite; will-change: transform, opacity; }
.ssc-spore.leaf { border-radius: 70% 30% 70% 30%; background: rgba(75, 122, 99, 0.22); }
@keyframes sscFloat {
  0%   { transform: translate3d(0, 0, 0) rotate(0deg); opacity: 0; }
  10%  { opacity: .9; }
  90%  { opacity: .9; }
  100% { transform: translate3d(40px, -112vh, 0) rotate(240deg); opacity: 0; }
}

/* ---- Page frame ----------------------------------------------------------------- */
[data-testid="stMainBlockContainer"], .block-container { max-width: 56rem; padding: 6rem 1.5rem 4rem 1.5rem; }
@media (max-width: 640px) { [data-testid="stMainBlockContainer"], .block-container { padding: 5.25rem 1rem 3rem 1rem; } }

/* ---- Top navigation bar (frosted glass) ------------------------------------------ */
.st-key-topnav {
  position: fixed; top: 0; left: 0; right: 0; z-index: 1000; height: 64px; box-sizing: border-box;
  display: flex !important; flex-direction: row !important; align-items: center; justify-content: space-between;
  flex-wrap: nowrap !important; gap: 12px !important;
  padding: 0 max(1rem, calc((100vw - 56rem) / 2 + 1.5rem));
  background: rgba(244, 251, 246, 0.84); -webkit-backdrop-filter: blur(14px); backdrop-filter: blur(14px);
  border-bottom: 1px solid rgba(37, 78, 59, 0.1);
}
.st-key-topnav > * { width: auto !important; min-width: 0; flex: 0 0 auto; margin: 0 !important; }
.ssc-brand { display: flex; align-items: center; gap: 10px; }
.ssc-brand-dot { width: 36px; height: 36px; border-radius: 9999px; background: var(--primary); color: #fff;
  display: inline-flex; align-items: center; justify-content: center; box-shadow: 0 1px 2px rgba(22, 29, 26, 0.12); flex: 0 0 auto; }
.ssc-brand-text { display: flex; flex-direction: column; line-height: 1.2; }
.ssc-brand-name { font-weight: 700; font-size: 16px; letter-spacing: -0.2px; color: var(--on-surface); white-space: nowrap; }
.ssc-brand-sub { font-size: 11px; color: var(--on-surface-variant); white-space: nowrap; }
.st-key-topnav [data-testid="stMarkdownContainer"] p { margin: 0; }

.st-key-navpills {
  display: flex !important; flex-direction: row !important; flex-wrap: nowrap !important; align-items: center;
  gap: 4px !important; padding: 4px; border-radius: 9999px;
  background: rgba(233, 240, 234, 0.8); border: 1px solid rgba(37, 78, 59, 0.1);
}
.st-key-navpills > * { width: auto !important; flex: 0 0 auto; margin: 0 !important; }
.st-key-navpills a[data-testid="stPageLink-NavLink"] {
  padding: 6px 16px; min-height: 0; border-radius: 9999px; text-decoration: none; transition: background-color 160ms ease, color 160ms ease;
}
.st-key-navpills a[data-testid="stPageLink-NavLink"] p { margin: 0; font-size: 14px; font-weight: 500; color: var(--on-surface-variant); white-space: nowrap; }
.st-key-navpills a[data-testid="stPageLink-NavLink"]:hover { background: rgba(37, 78, 59, 0.08); }
.st-key-navpills a[data-testid="stPageLink-NavLink"]:hover p { color: var(--on-surface); }
.st-key-navpills a[data-testid="stPageLink-NavLink"][aria-current="page"] { background: var(--primary); box-shadow: 0 1px 3px rgba(22, 29, 26, 0.18); }
.st-key-navpills a[data-testid="stPageLink-NavLink"][aria-current="page"] * { color: #fff !important; font-weight: 600; }
@media (max-width: 640px) {
  .st-key-topnav { height: 56px; }
  .ssc-brand-sub { display: none; }
  .ssc-brand-name { font-size: 15px; }
  .st-key-navpills a[data-testid="stPageLink-NavLink"] { padding: 5px 12px; }
  .st-key-navpills a[data-testid="stPageLink-NavLink"] p { font-size: 12px; }
}
@media (max-width: 520px) { .ssc-brand-text { display: none; } }

/* ---- Type scale ------------------------------------------------------------------ */
.ssc-h1 { font-size: 30px; line-height: 38px; letter-spacing: -0.6px; font-weight: 700; color: var(--on-surface); margin: 0 0 8px 0; }
.ssc-lead { font-size: 16px; line-height: 26px; color: var(--on-surface-variant); max-width: 65ch; margin: 0; }
.ssc-title { font-size: 16px; line-height: 24px; font-weight: 600; letter-spacing: -0.1px; color: var(--on-surface); margin: 0; }
.ssc-sub { font-size: 14px; line-height: 22px; color: var(--on-surface-variant); margin: 0; }
.ssc-label-sm { font-size: 12px; line-height: 16px; font-weight: 500; letter-spacing: .2px; color: var(--on-surface-variant); margin: 0; }
.ssc-headline-md { font-size: 18px; line-height: 26px; font-weight: 600; letter-spacing: -0.2px; color: var(--on-surface); margin: 0; }
.ssc-headline-lg { font-size: 24px; line-height: 32px; font-weight: 600; letter-spacing: -0.4px; color: var(--on-surface); margin: 0; }
.ssc-q { font-size: 16px; line-height: 26px; color: var(--on-surface); margin: 0 0 4px 0; }
@media (max-width: 640px) { .ssc-h1 { font-size: 24px; line-height: 32px; letter-spacing: -0.4px; } }

/* ---- Notice ---------------------------------------------------------------------- */
.ssc-notice { display: flex; gap: 10px; align-items: flex-start; background: var(--surface-container); border-radius: 16px; padding: 16px; margin-top: 16px; }
.ssc-notice .material-symbols-outlined { color: var(--primary); margin-top: 2px; }
.ssc-notice p { margin: 0; font-size: 14px; line-height: 22px; color: var(--on-surface-variant); }

/* ---- Cards: any container whose key starts with card_ ---------------------------- */
[class*="st-key-card_"] {
  background: rgba(255, 255, 255, 0.94); -webkit-backdrop-filter: blur(8px); backdrop-filter: blur(8px);
  border: 1px solid var(--card-border); border-radius: 20px; padding: 24px;
  box-shadow: 0 4px 20px rgba(22, 29, 26, 0.04); gap: 1rem;
}
[class*="st-key-card_"] [data-testid="stMarkdownContainer"] p,
[class*="st-key-card_"] [data-testid="stMarkdownContainer"] li { font-size: 14px; line-height: 22px; color: var(--on-surface-variant); }
[class*="st-key-card_"] [data-testid="stMarkdownContainer"] strong { color: var(--on-surface); }
[class*="st-key-card_"] [data-testid="stMarkdownContainer"] code { background: var(--surface-container); color: var(--primary); border-radius: 6px; padding: 2px 6px; font-size: 12px; }
[class*="st-key-card_"] [data-testid="stMarkdownContainer"] a { color: var(--primary); font-weight: 500; }
.ssc-card-head { display: flex; align-items: center; gap: 12px; }
.ssc-card-head p { margin: 0; }
.ssc-icon-circle { display: inline-flex; align-items: center; justify-content: center; width: 40px; height: 40px; flex: 0 0 auto; border-radius: 9999px; background: var(--surface-container); color: var(--primary); }
.ssc-icon-circle.warm { background: var(--secondary-container); color: var(--secondary); }
.ssc-sep { border: 0; border-top: 1px solid var(--surface-container); margin: 8px 0 4px 0; }

/* ---- Landing hero: tree, aura and cue ------------------------------------------- */
.st-key-ssc_hero { min-height: 68vh; align-items: center; justify-content: center; text-align: center; gap: 0; animation: sscFadeIn 0.28s cubic-bezier(0.16, 1, 0.3, 1); }
.st-key-ssc_test { gap: 1.5rem; animation: sscFadeIn 0.28s cubic-bezier(0.16, 1, 0.3, 1); }
@keyframes sscFadeIn { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }

.st-key-tree_hero { position: relative !important; width: min(100%, 360px) !important; max-width: 100%; margin: 0 auto 8px auto; align-items: center; gap: 0; border-radius: 28px; }
.st-key-tree_hero [data-testid="stElementContainer"]:has([data-testid="stButton"]),
.st-key-tree_hero [data-testid="stLayoutWrapper"]:has([data-testid="stButton"]),
.st-key-tree_hero [data-testid="stButton"] { position: absolute !important; inset: 0 !important; width: 100% !important; height: 100% !important; margin: 0 !important; z-index: 20 !important; }
.st-key-tree_hero [data-testid="stButton"] > button, .st-key-tree_hero .stButton > button { width: 100% !important; min-height: 100% !important; height: 100% !important; cursor: pointer !important; border: 0 !important; border-radius: 28px !important; background: transparent !important; box-shadow: none !important; color: transparent !important; opacity: .015 !important; padding: 0 !important; }
.st-key-tree_hero button p { color: transparent !important; font-size: 1px !important; }
.st-key-tree_hero:has(button:focus-visible) { outline: 3px solid var(--primary); outline-offset: 6px; }

.ssc-tree-aura {
  width: 208px; height: 208px; border-radius: 9999px; display: flex; align-items: center; justify-content: center; margin: 0 auto 16px auto;
  background: radial-gradient(circle, rgba(181, 226, 201, 0.65) 0%, rgba(233, 240, 234, 0.3) 65%, transparent 100%);
  animation: sscPulseAura 3.4s ease-in-out infinite;
  transition: transform 0.28s cubic-bezier(0.2, 0.8, 0.2, 1), box-shadow 0.28s ease;
}
.ssc-tree-aura img { width: 144px; height: 144px; transform-origin: 70px 122px; animation: sscSway 4.8s ease-in-out infinite; }
.st-key-tree_hero:hover .ssc-tree-aura { transform: scale(1.07); box-shadow: 0 20px 48px rgba(37, 78, 59, 0.24), 0 0 0 12px rgba(181, 226, 201, 0.45); animation-play-state: paused; }
.st-key-tree_hero:active .ssc-tree-aura { transform: scale(0.98); }
@keyframes sscPulseAura {
  0%, 100% { box-shadow: 0 12px 32px rgba(37, 78, 59, 0.14), 0 0 0 0 rgba(37, 78, 59, 0.22); }
  50%      { box-shadow: 0 18px 42px rgba(37, 78, 59, 0.2), 0 0 0 16px rgba(37, 78, 59, 0); }
}
@keyframes sscSway { 0%, 100% { transform: rotate(-1.6deg); } 50% { transform: rotate(1.6deg); } }
.ssc-cue-wrap { display: flex; justify-content: center; margin-bottom: 20px; }
.ssc-cue {
  display: inline-flex; align-items: center; gap: 8px; background: #fff; color: var(--primary); border: 1px solid rgba(37, 78, 59, 0.25);
  padding: 8px 16px; border-radius: 9999px; font-size: 14px; font-weight: 600; box-shadow: 0 1px 2px rgba(22, 29, 26, 0.08);
  transition: background-color 160ms ease, color 160ms ease; animation: sscBob 2.4s ease-in-out infinite;
}
.ssc-cue .material-symbols-outlined { font-size: 18px; }
.st-key-tree_hero:hover .ssc-cue { background: var(--primary); color: #fff; }
@keyframes sscBob { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-4px); } }
.ssc-hero-title { font-size: 36px; line-height: 44px; font-weight: 700; letter-spacing: -0.8px; color: var(--on-surface); max-width: 36rem; margin: 12px auto 12px auto; }
.ssc-hero-lead { font-size: 16px; line-height: 26px; color: var(--on-surface-variant); max-width: 32rem; margin: 0 auto 28px auto; }
.ssc-hero-lead strong { color: var(--primary); font-weight: 600; }
.ssc-chips { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 12px; }
.ssc-chip-soft { display: inline-flex; align-items: center; gap: 6px; background: var(--surface-container); padding: 6px 12px; border-radius: 9999px; font-size: 12px; color: var(--on-surface-variant); }
.ssc-chip-soft .material-symbols-outlined { font-size: 15px; color: var(--primary); }
@media (max-width: 640px) {
  .ssc-tree-aura { width: 192px; height: 192px; }
  .ssc-tree-aura img { width: 128px; height: 128px; }
  .ssc-hero-title { font-size: 28px; line-height: 36px; }
}

/* ---- Back buttons and badges ----------------------------------------------------- */
.st-key-back_top button, .st-key-back_bottom button {
  border-radius: 9999px; background: #fff; color: var(--primary); border: 1px solid var(--outline-variant);
  font-weight: 600; box-shadow: 0 1px 2px rgba(22, 29, 26, 0.06); transition: all 160ms ease;
}
.st-key-back_top button p, .st-key-back_bottom button p { color: inherit; font-weight: 600; font-size: 14px; }
.st-key-back_top button:hover { background: var(--surface-container); border-color: var(--primary); color: var(--primary); }
.st-key-back_bottom { align-items: center; margin-top: 8px; }
.st-key-back_bottom button { padding: 10px 28px; border-color: rgba(37, 78, 59, 0.3); }
.st-key-back_bottom button:hover { background: var(--primary); color: #fff; border-color: var(--primary); }
.ssc-badge { display: inline-block; font-size: 12px; font-weight: 500; color: var(--on-surface-variant); background: var(--surface-container); padding: 6px 12px; border-radius: 9999px; }
.ssc-right { text-align: right; }
@media (max-width: 640px) { .ssc-right { text-align: left; } }

/* ---- Preset bar buttons ---------------------------------------------------------- */
[class*="st-key-card_presets"] button { border-radius: 9999px; border: none; font-weight: 500; transition: background-color 140ms ease; }
[class*="st-key-card_presets"] button p { font-weight: 500; }
[class*="st-key-card_presets"] [data-testid="stBaseButton-secondary"] { background: var(--surface-container); color: var(--on-surface-variant); }
[class*="st-key-card_presets"] [data-testid="stBaseButton-secondary"]:hover { background: var(--surface-high); color: var(--on-surface); }
[class*="st-key-card_presets"] [data-testid="stBaseButton-primary"] { background: var(--primary) !important; color: var(--on-primary) !important; box-shadow: 0 3px 10px rgba(37, 78, 59, 0.22); }
[class*="st-key-card_presets"] [data-testid="stBaseButton-primary"] p { color: var(--on-primary) !important; }
[class*="st-key-card_presets"] [data-testid="stBaseButton-primary"]:hover { background: var(--primary-container) !important; }
[class*="st-key-card_presets"] [data-testid="stBaseButton-tertiary"] { background: transparent; color: var(--on-surface-variant); }
[class*="st-key-card_presets"] [data-testid="stBaseButton-tertiary"]:hover { background: var(--surface-container); color: var(--on-surface); }

/* ---- Answer pills ---------------------------------------------------------------- */
[data-testid="stBaseButton-pills"], button[kind="pills"] { border-radius: 9999px; background: var(--surface-container); color: var(--on-surface-variant); border: 1px solid transparent; padding: 6px 16px; font-size: 14px; font-weight: 500; transition: all 140ms ease; }
[data-testid="stBaseButton-pills"]:hover, button[kind="pills"]:hover { background: var(--surface-high); color: var(--on-surface); }
[data-testid="stBaseButton-pillsActive"], button[kind="pillsActive"] { border-radius: 9999px; background: var(--primary) !important; color: var(--on-primary) !important; border: 1px solid transparent !important; padding: 6px 16px; font-size: 14px; font-weight: 500; box-shadow: 0 3px 10px rgba(37, 78, 59, 0.22); }
[data-testid="stBaseButton-pillsActive"]:hover, button[kind="pillsActive"]:hover { background: var(--primary-container) !important; }
[data-testid="stBaseButton-pillsActive"] p, [data-testid="stBaseButton-pillsActive"] span, button[kind="pillsActive"] p, button[kind="pillsActive"] span { color: var(--on-primary) !important; }

/* ---- Progress: sticky card at the bottom of the viewport ------------------------- */
.st-key-card_progress,
[data-testid="stLayoutWrapper"]:has(> .st-key-card_progress),
[data-testid="stElementContainer"]:has(> .st-key-card_progress) { position: sticky; bottom: 16px; z-index: 20; }
.st-key-card_progress { padding: 20px; gap: 0; border-color: rgba(37, 78, 59, 0.15); box-shadow: 0 10px 30px rgba(22, 29, 26, 0.1); }
.ssc-progress-top { display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 8px; }
.ssc-progress-count { font-size: 14px; font-weight: 600; color: var(--primary); font-variant-numeric: tabular-nums; }
.ssc-track { width: 100%; height: 10px; border-radius: 9999px; background: var(--surface-container); overflow: hidden; }
.ssc-fill { height: 100%; border-radius: 9999px; background: var(--primary); transition: width 300ms ease; }

/* ---- Results --------------------------------------------------------------------- */
[class*="st-key-card_results"] { padding: 32px; gap: 1.5rem; }
@media (max-width: 640px) { [class*="st-key-card_results"] { padding: 20px; } }
.ssc-eyebrow { font-size: 12px; font-weight: 500; letter-spacing: .08em; text-transform: uppercase; color: var(--on-surface-variant); }
.ssc-chip { display: inline-flex; align-items: center; gap: 4px; border-radius: 9999px; padding: 4px 16px; font-size: 12px; font-weight: 500; font-variant-numeric: tabular-nums; }
.ssc-top { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px; margin-bottom: 8px; }
.ssc-bars { background: var(--surface-low); border-radius: 16px; padding: 24px; display: flex; flex-direction: column; gap: 16px; }
.ssc-row { display: grid; grid-template-columns: 1fr; gap: 8px; align-items: center; }
@media (min-width: 640px) { .ssc-row { grid-template-columns: 4fr 7fr 1fr; } }
.ssc-row-name { font-size: 14px; line-height: 20px; font-weight: 500; color: var(--on-surface); margin: 0; }
.ssc-row-pct { font-size: 12px; line-height: 16px; font-weight: 500; color: var(--on-surface-variant); margin: 0; font-variant-numeric: tabular-nums; }
.ssc-row-pct.stand { color: var(--secondary); }
.ssc-bar { position: relative; height: 12px; border-radius: 9999px; background: var(--surface-highest); }
.ssc-bar-fill { height: 100%; border-radius: 9999px; background: var(--primary); }
.ssc-bar-fill.stand { background: var(--secondary); }
.ssc-avg { position: absolute; top: -4px; height: 20px; width: 2px; background: var(--on-surface); }
.ssc-val { text-align: right; font-size: 14px; font-weight: 500; color: var(--on-surface); font-variant-numeric: tabular-nums; }
.ssc-legend { display: flex; align-items: center; gap: 16px; font-size: 12px; font-weight: 500; color: var(--on-surface-variant); }
.ssc-legend span.item { display: inline-flex; align-items: center; gap: 4px; }
.ssc-swatch { width: 12px; height: 12px; border-radius: 4px; background: var(--primary); display: inline-block; }
.ssc-tick { width: 2px; height: 14px; background: var(--on-surface); display: inline-block; }
.ssc-next { background: var(--surface-container); border-radius: 16px; padding: 24px; }
.ssc-next .ssc-card-head { gap: 8px; }
.ssc-next ul { margin: 8px 0 0 0; padding-left: 24px; font-size: 14px; line-height: 22px; color: var(--on-surface-variant); }
.ssc-next li { margin-bottom: 4px; }

/* ---- Campus Insights ------------------------------------------------------------- */
.ssc-stat { background: rgba(255, 255, 255, 0.94); -webkit-backdrop-filter: blur(8px); backdrop-filter: blur(8px); border: 1px solid var(--card-border);
  border-radius: 20px; padding: 20px; box-shadow: 0 4px 20px rgba(22, 29, 26, 0.04); height: 100%; }
.ssc-stat .k { font-size: 12px; font-weight: 500; letter-spacing: .06em; text-transform: uppercase; color: var(--on-surface-variant); margin: 0 0 4px 0; }
.ssc-stat .v { font-size: 26px; line-height: 32px; font-weight: 700; letter-spacing: -0.4px; color: var(--on-surface); margin: 0; font-variant-numeric: tabular-nums; }
.ssc-stat .s { font-size: 12px; color: var(--on-surface-variant); margin: 4px 0 0 0; }
.ssc-stack { display: flex; width: 100%; height: 36px; border-radius: 9999px; overflow: hidden; font-size: 12px; font-weight: 600; box-shadow: inset 0 1px 3px rgba(22, 29, 26, 0.12); }
.ssc-stack > div { display: flex; align-items: center; justify-content: center; }
.ssc-stack-legend { display: flex; flex-wrap: wrap; gap: 8px 16px; margin-top: 12px; font-size: 12px; color: var(--on-surface-variant); }
.ssc-stack-legend span { display: inline-flex; align-items: center; gap: 6px; }
.ssc-stack-legend i { width: 12px; height: 12px; border-radius: 3px; display: inline-block; }
[data-testid="stSelectbox"] [data-baseweb="select"] > div { border-radius: 12px; background: #fff; border-color: var(--outline-variant); }
[data-testid="stSelectbox"] label p { font-size: 12px; font-weight: 600; color: var(--on-surface-variant); }
[data-testid="stExpander"] details { border-radius: 16px; border: 1px solid var(--card-border); background: rgba(233, 240, 234, 0.5); }
[data-testid="stExpander"] summary p { font-size: 14px; font-weight: 500; color: var(--on-surface); }
[data-testid="stAlert"] { border-radius: 16px; }

/* ---- Motion preferences: decorative CSS motion only (the particles are always on) -- */
@media (prefers-reduced-motion: reduce) {
  .ssc-tree-aura, .ssc-tree-aura img, .ssc-cue, .st-key-ssc_hero, .st-key-ssc_test { animation: none !important; }
}
"""


def inject_css() -> None:
    st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)


# --------------------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------------------
def icon(name: str, size: int = 20) -> str:
    return f'<span class="material-symbols-outlined" style="font-size:{size}px" aria-hidden="true">{name}</span>'


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def card_head(icon_name: str, title: str, subtitle: str = "", warm: bool = False) -> str:
    """Icon circle + title (+ optional subtitle), as used at the top of every card."""
    sub = f'<p class="ssc-label-sm">{esc(subtitle)}</p>' if subtitle else ""
    warm_cls = " warm" if warm else ""
    return (
        f'<div class="ssc-card-head"><span class="ssc-icon-circle{warm_cls}">{icon(icon_name)}</span>'
        f'<div><p class="ssc-headline-md">{esc(title)}</p>{sub}</div></div>'
    )


# --------------------------------------------------------------------------------------
# Tree illustration (same drawing as the design reference)
# --------------------------------------------------------------------------------------
TREE_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 140 140" fill="none">'
    '<ellipse cx="70" cy="124" rx="34" ry="6" fill="#254E3B" fill-opacity="0.16"/>'
    '<path d="M70 122V74" stroke="#5C4033" stroke-width="6.5" stroke-linecap="round"/>'
    '<path d="M70 94L53 81" stroke="#5C4033" stroke-width="4.5" stroke-linecap="round"/>'
    '<path d="M70 86L87 73" stroke="#5C4033" stroke-width="4.5" stroke-linecap="round"/>'
    '<circle cx="48" cy="70" r="24" fill="#3D6652"/><circle cx="92" cy="70" r="24" fill="#2E5A44"/>'
    '<circle cx="70" cy="48" r="29" fill="#254E3B"/><circle cx="57" cy="56" r="19" fill="#4B7A63"/>'
    '<circle cx="83" cy="57" r="18" fill="#36624D"/>'
    '<circle cx="62" cy="39" r="3.8" fill="#B5E2C9"/><circle cx="81" cy="47" r="3.2" fill="#B5E2C9"/>'
    '<circle cx="46" cy="65" r="3.2" fill="#B5E2C9"/><circle cx="93" cy="64" r="3.8" fill="#B5E2C9"/>'
    '<circle cx="71" cy="61" r="2.8" fill="#E9F0EA"/></svg>'
)
TREE_DATA_URI = "data:image/svg+xml;base64," + base64.b64encode(TREE_SVG.encode()).decode()


def tree_html() -> str:
    return (
        '<div class="ssc-tree-aura"><img src="' + TREE_DATA_URI + '" alt=""></div>'
        '<div class="ssc-cue-wrap"><div class="ssc-cue">' + icon("touch_app", 18)
        + "<span>Click the tree to begin your stress check</span></div></div>"
    )


# --------------------------------------------------------------------------------------
# Floating particles: always on, no toggle
# --------------------------------------------------------------------------------------
def _fallback_spores() -> str:
    """Create lightweight CSS-animated botanical particles in the Streamlit document."""
    rng = random.Random(7)
    spans = []
    for _ in range(24):
        size = rng.uniform(4.5, 9.5)
        leaf = " leaf" if rng.random() > 0.52 else ""
        spans.append(
            f'<span class="ssc-spore{leaf}" aria-hidden="true" style="left:{rng.uniform(0, 98):.1f}%;'
            f'width:{size * (1.6 if leaf else 1):.1f}px;height:{size:.1f}px;'
            f'animation-duration:{rng.uniform(24, 46):.1f}s;'
            f'animation-delay:-{rng.uniform(0, 42):.1f}s"></span>'
        )
    return "".join(spans)


def render_particles() -> None:
    """Render continuously animated ambient particles; there is intentionally no toggle."""
    with st.container(key="ssc_fx"):
        st.markdown(_fallback_spores(), unsafe_allow_html=True)


# --------------------------------------------------------------------------------------
# Top navigation bar
# --------------------------------------------------------------------------------------
def render_topnav(pages: list, current) -> None:
    """Frosted top bar: brand on the left, one pill per page on the right."""
    with st.container(key="topnav"):
        st.markdown(
            '<div class="ssc-brand"><span class="ssc-brand-dot">' + icon("eco", 20) + "</span>"
            '<div class="ssc-brand-text"><span class="ssc-brand-name">Student Stress Check</span>'
            '<span class="ssc-brand-sub">Botanical Reflection &amp; Survey</span></div></div>',
            unsafe_allow_html=True,
        )
        with st.container(key="navpills"):
            for page in pages:
                st.page_link(page, label=page.title)

    # Belt and braces for the active pill, in case a Streamlit version omits aria-current.
    path = (getattr(current, "url_path", "") or "").strip("/")
    suffix = f"/{path}" if path else "/"
    st.markdown(
        "<style>.st-key-navpills a[data-testid=\"stPageLink-NavLink\"][href$=\"" + suffix + "\"]"
        "{background:#254E3B;box-shadow:0 1px 3px rgba(22,29,26,.18)}"
        ".st-key-navpills a[data-testid=\"stPageLink-NavLink\"][href$=\"" + suffix + "\"] *"
        "{color:#fff !important;font-weight:600}</style>",
        unsafe_allow_html=True,
    )
