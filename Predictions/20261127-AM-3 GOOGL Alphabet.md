---
id: 20261127-AM-3
ticker: GOOGL
name: Alphabet
market: US
direction: up
confidence: low
horizon: 5
made_at: 2026-11-27
session: AM
due_date: 2026-12-03
ref_price: 273.1
benchmark: QQQ
benchmark_ref: 633.93
reasoning_type: rotation
status: scored
result: hit
exit_price: 291.71
benchmark_exit: 672.16
stock_return: 6.81
excess_return: 0.78
scored_at: 2026-12-04 08:00
tags:
- prediction
- conf/low
- pred/hit
- market/us
- dir/up
- reason/rotation
---

## 預測

預測Alphabet（GOOGL）在 5 個交易日內表現贏 QQQ（信心：低）。

## 數值依據

- 參考價：273.1（收盤 2026-11-25）
- 基準：QQQ 參考價 633.93（收盤 2026-11-25）
- 預測建立：2026-11-27 08:00（AM）
- 到期日：2026-12-03
- 預測期間：5 個交易日

GOOGL 11/25 收273.10（-2.1%）；QQQ 633.93。美股11/26感恩節休市，11/27半日盤（1:00pm ET收）；11/26晚間 S&P期貨+0.7%、Nasdaq-100期貨+0.6%（CNBC）。Polymarket 12月FOMC升息25bp機率約93%（X News彙整，未獨立查證）。

## 推論理由

TPU在第三方推論基準（inference benchmark）中每美元效能勝過NVIDIA，強化「Google自有算力成本較低、少受NVIDIA定價影響」的敘事；NVIDIA治理風險讓資金從GPU單一供應商移往垂直整合（vertical integration）的雲端廠 → 預期5個美股交易日跑贏QQQ。

## 觸發新聞

SemiAnalysis InferenceX：TPU v7 (Ironwood) vs GB300 NVL72 AgentX 結果、每美元效能比較；S&P 將NVIDIA列入CreditWatch負向（CNBC 11/26）。

- [TPU v7 (Ironwood) vs GB300 NVL72: AgentX Results | InferenceX](https://inferencex.semianalysis.com/hardware/tpu-v7-ironwood-vs-gb300-nvl72-agentx-results)
- [Trainium3 and TPU beat Nvidia on perf per dollar in SemiAnalysis AgentX](https://readmodelmag.com/stories/trainium-tpu-inferencex-nvidia)
- [Nvidia rating could be cut due to 'rising' M&G risk, says S&P Global（CNBC）](https://www.cnbc.com/2026/11/26/nvidia-market-governance-risk.html)

## 推論失效條件

Fed 12月升息機率（約93%）推升殖利率、大型成長股整體估值下修且GOOGL跟跌更多；Anthropic等AI股續挫拖累雲端資本支出（CapEx）信心；監管／反壟斷新消息。

## 結果與檢討

- 計分時間：2026-12-04 08:00
- 出場價：291.71；基準出場：QQQ 672.16
- 個股報酬：6.81%；基準報酬：6.03%
- 超額報酬（excess return）：0.78%
- 結果：命中（hit）

命中但超額報酬只有約 +0.8%：GOOGL 這段 +6.8% 大部分是大盤 beta（QQQ 同期 +6.0%），TPU 題材在 11/30 衝到 295 後就回落，真正的 alpha 很薄，低信心是合理的。
