import React from "react";
import { spring, useCurrentFrame } from "remotion";
import { C1_DUR, C1_SUBS } from "./data";
import { BEHIND_C1 } from "./behind";
import { Appear, F, FPS, People, Pill, Sfx } from "./kit";
import { Clip } from "./kit2";

const OutcomeChain: React.FC<{ from: number; labels: string[] }> = ({ from, labels }) => {
  const frame = useCurrentFrame();
  return (
    <div style={{ display: "flex", alignItems: "center", justifyContent: "center", gap: 18, whiteSpace: "nowrap" }}>
      {labels.map((label, i) => {
        const k = spring({ frame: frame - (from + i * 0.35) * FPS, fps: FPS, config: { damping: 15, stiffness: 190 } });
        return (
          <React.Fragment key={label}>
            {i > 0 ? <div style={{ fontFamily: F.key, fontSize: 52, color: "#BDBDC5", opacity: Math.min(1, k * 2) }}>→</div> : null}
            <div style={{ padding: "18px 30px", border: "2px solid rgba(255,255,255,0.75)", background: "rgba(18,18,22,0.84)", boxShadow: "0 10px 22px rgba(0,0,0,0.45)", fontFamily: F.key, fontSize: 54, color: "#fff", opacity: Math.min(1, k * 2), transform: `translateY(${(1 - k) * 30}px) scale(${0.92 + 0.08 * k})` }}>{label}</div>
          </React.Fragment>
        );
      })}
      <Sfx at={from} name="pos1" />
    </div>
  );
};

const T = (text: string) => C1_SUBS.find(([,, s]) => s.startsWith(text))?.[0] ?? 0;

export const C1: React.FC<{ overlayOnly?: boolean }> = ({ overlayOnly }) => {
  const dur = C1_DUR;
  const t1 = T("也很难按照这个去收费");
  const t2 = T("这个转化成按结果付费的");
  const t3 = T("但他其实是愿意付费的");
  const t4 = T("结果为导向的这种服务");
  return (
    <Clip n="c1" subs={C1_SUBS} behind={BEHIND_C1} title={["别卖工具", "卖结果", "Raas"]} wins={[[7.6, dur]]} overlayOnly={overlayOnly}>
      <Appear from={7.8} to={t1 + 2.8} x={540} y={350} enter="up" sfx="pop"><Pill text="听不懂" size={92} kind="key" prefix="01" /></Appear>
      <Appear from={7.8} to={t2 + 0.4} x={540} y={540} enter="fade" float={false}><OutcomeChain from={7.8} labels={["工具语言", "老板听不懂"]} /></Appear>
      <Appear from={t2} to={t3 + 0.5} x={540} y={250} enter="drop" sfx="shutter"><Pill text="Raas 模式" size={86} kind="key" prefix="02" /></Appear>
      <Appear from={t2 + 0.8} to={t3 + 0.5} x={540} y={620} enter="fade" float={false}><People n={5} at={t2 + 0.8} size={86} leaveAt={t3 + 0.5} /></Appear>
      <Appear from={t3} to={t4 + 0.5} x={540} y={250} enter="up" sfx="pop"><Pill text="愿意付费" size={88} kind="key" prefix="03" /></Appear>
      <Appear from={t3 + 0.6} to={t4 + 0.5} x={540} y={560} enter="fade" float={false}><OutcomeChain from={t3 + 0.6} labels={["指标", "收入", "结果"]} /></Appear>
      <Appear from={t4} to={dur} x={540} y={360} enter="fade" float={false}><Pill text="结果导向" size={92} kind="key" prefix="04" /></Appear>
      <Sfx at={t4} name="boom" />
    </Clip>
  );
};
