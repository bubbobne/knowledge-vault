# 📊 Java GC Log Analysis Guide

## 🎯 Goal
Learn how to read and interpret Garbage Collection (GC) logs to diagnose performance issues.

---

## 🔧 Enable GC Logging

### Java 9+
```
-Xlog:gc*:file=gc.log:time,uptime,level,tags
```

### Java 8
```
-XX:+PrintGCDetails -XX:+PrintGCDateStamps -Xloggc:gc.log
```

---

## 🧠 Key Concepts

- **Pause Time** → Application stopped (bad if long)
- **Throughput** → % time not in GC
- **Allocation Rate** → Object creation speed
- **Promotion** → Objects moving to Old Gen

---

## 📄 Example Log

```
[2.345s][info][gc] GC(0) Pause Young (G1 Evacuation Pause) 45M->12M(256M) 5.678ms
```

### Breakdown:
- `2.345s` → Time since start
- `GC(0)` → GC event ID
- `Pause Young` → Type
- `45M->12M` → Memory before/after
- `256M` → Total heap
- `5.678ms` → Pause duration

---

## 🔍 What to Look For

### 🔴 Problem Signals

- Frequent GC pauses
- Long pauses (>100ms for most apps)
- Full GC events
- Heap always near max

---

### 🟢 Healthy Signals

- Short pauses (<10ms ideal)
- Stable heap usage
- Few Full GC events

---

## 📊 GC Types in Logs

### Young GC
- Fast
- Frequent
- Normal

### Full GC
- Slow
- Should be rare

### Mixed GC (G1)
- Cleans both young + old

---

## 🧪 Tools for Analysis

- **GCViewer**
- **GCEasy**
- **JDK Mission Control**
- **Java Flight Recorder**

---

## ⚙️ Tuning Tips

- Increase heap size → fewer GC
- Reduce allocations → less pressure
- Choose right GC:
  - Throughput → Parallel
  - Balanced → G1
  - Low latency → ZGC

---

## 📌 Quick Checklist

- Are pauses too long?
- Are Full GCs frequent?
- Is heap saturated?
- Is allocation rate too high?

---

## 🚀 Advanced Insight

- High allocation rate → CPU bound GC
- Promotion failures → Old Gen too small
- Long pauses → wrong GC or heap config

---

## 🧠 Final Thought

> GC logs are the "X-ray" of your JVM.
> If performance is bad, the answer is often inside them.
