# BlueFund – Trading Journal App: Beta Testing Plan

**App:** BlueFund – Trading Journal (`in.bluefund.app`)  
**Play Store Link:** https://play.google.com/store/apps/details?id=in.bluefund.app  
**Goal:** Thoroughly test functionality, stress/performance limits, UI/UX usability, and edge cases from a real trader's perspective, and prepare actionable bug reports and product ideas for the Bluestock Fintech standup.

---

## 1. Test Environment Setup

Record your test environment before starting so every bug report is reproducible:

| Field | Details |
| :--- | :--- |
| **Tester Name** | |
| **Device Model** | |
| **Android Version** | |
| **App Version (Beta)** | |
| **Network Tested** | Wi-Fi / 4G / 5G / Offline |
| **Screen Size / DPI** | |

---

## 2. Functional Test Checklist

### A. Onboarding, Authentication & Account
- [ ] **First-launch experience:** App opens cleanly without crashes; onboarding screens (if any) are clear, skippable, and responsive.
- [ ] **Sign-up / Login:** Email/Phone/Google OAuth flows work; validation messages appear for invalid email, weak password, or wrong OTP.
- [ ] **Session persistence:** Closing and reopening the app keeps the user logged in.
- [ ] **Password reset & Logout:** Forgot-password flow works; logging out clears sensitive local state and returns cleanly to login.

### B. Core Flow — Logging & Managing Trades
- [ ] **Create trade (basic):** Add a trade with symbol/ticker, direction (Buy/Long or Sell/Short), entry price, exit price, quantity, and date/time.
- [ ] **Open vs. Closed trades:** Verify logging an open position (no exit price yet) and later closing/updating it.
- [ ] **Charges & Brokerage:** Check if brokerage, taxes, STT, or custom fees are supported and accurately deducted in Net P&L.
- [ ] **Risk management fields:** Test Stop-Loss, Target, Risk-Reward (R:R) auto-calculation, and position sizing.
- [ ] **Journaling context:** Add setup tags, strategy labels, emotion/psychology tags, trade notes, and chart screenshots/images.
- [ ] **Edit & Delete trade:** Edit an existing trade and confirm dashboard metrics recalculate immediately; delete a trade and check for confirmation prompt / undo option.

### C. Journal List, Search, Filters & Sorting
- [ ] **Search:** Search by ticker/symbol, strategy tag, or note keywords.
- [ ] **Filters:** Filter by date range, win/loss, asset class (Equity, F&O, Crypto, Forex), strategy, or tags.
- [ ] **Sorting:** Sort by newest/oldest, highest profit, biggest loss, or symbol.
- [ ] **Empty states:** Verify helpful empty states appear when no trades exist or when filters return zero matches.

### D. Analytics, Charts & P&L Accuracy
- [ ] **Math verification:** Manually verify Gross P&L, Net P&L, Win Rate %, Average Win/Loss, Profit Factor, and Expectancy against 5–10 sample trades.
- [ ] **Visualizations:** Check equity curve, daily/monthly P&L calendar, drawdown chart, and win/loss breakdown for clipping, overlapping labels, or wrong axes.
- [ ] **Date-range sync:** Changing the timeframe (Today / 1W / 1M / YTD / All) updates all cards and charts consistently.

### E. Data Import / Export & Settings
- [ ] **Import (CSV / Broker):** If supported, test valid CSV, malformed CSV, missing columns, and duplicate trade handling.
- [ ] **Export (CSV / PDF):** Export journal data and verify formatting, totals, and file opening on Android.
- [ ] **Theme & Preferences:** Switch between Light/Dark mode, currency symbol (INR/USD), and notification/reminder settings.
- [ ] **Security:** Test app lock (PIN/Biometric) if available.

---

## 3. Stress, Edge-Case & Performance Testing

### A. Input & Boundary Validation
- [ ] **Extreme numbers:** Enter `0`, negative numbers, very large quantities (`999999999`), and high-precision decimals (`0.00000123`).
- [ ] **Text limits:** Paste 2,000+ characters, emojis, or special characters (`<script>`, quotes, newlines) into trade notes and ticker fields.
- [ ] **Date edge cases:** Try future trade dates, exit timestamp earlier than entry timestamp, and leap-year dates.

### B. Volume & UI Performance
- [ ] **High trade volume:** Log or import 100+ (ideally 500+) trades; measure app startup time, list scroll smoothness (FPS/jank), and analytics load time.
- [ ] **Large media:** Attach high-resolution screenshots (5MB–10MB+) to multiple trades; check memory usage, lag, or out-of-memory crashes.
- [ ] **Rapid interactions:** Double-tap the **Save** button quickly (check for duplicate entries), rapidly switch bottom tabs, and spam filter toggles.

### C. Network, Lifecycle & Device Resilience
- [ ] **Offline behavior:** Turn on Airplane Mode, try logging/editing a trade, then reconnect — check for data loss, silent failures, or sync conflicts.
- [ ] **Slow/flaky network:** Test on throttled or weak mobile data; verify loading spinners, timeouts, and retry buttons.
- [ ] **App lifecycle:** Background the app mid-form (for 5+ minutes), switch apps, rotate screen (portrait/landscape), or deny storage/camera permissions.
- [ ] **Accessibility:** Increase system font size to Large/Largest and check for text truncation or overlapping buttons.

---

## 4. Real-User & Product Evaluation Lens

While testing, keep notes on:
1. **Time-to-log:** How many taps/seconds does it take to log a single trade right after closing it? Can a busy intraday trader use it effortlessly?
2. **Trust & accuracy:** Do all numbers match? Any rounding or currency formatting quirks?
3. **Actionable insights:** Does the journal help the trader *improve* (e.g., spotting overtrading, revenge trading, best-performing setups), or is it just a passive log?
4. **Standout ideas:** What 1–2 features would make you choose BlueFund over Excel/Notion/other trading journals—and could you pitch building one with a team?
