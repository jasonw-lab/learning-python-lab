# learning-python-lab

Python を **Rust / Go と同一思想（TDD・tests 中心・コア知識重視）**で学習するための  
**学習用プロジェクト設計 & Code生成プロンプトまとめ**。

---

## 🎯 プロジェクトの目的

- Python の **実務コア知識・設計感覚**を最短距離で習得
- pytest を用いた **TDD（テスト駆動）学習**
- **1ファイル = 1学習テーマ**
- Rust / Go 学習ラボと同じ構造・粒度
- **AI関連は独立フォルダで明確に分離**

---

## ❌ 対象外（学習価値が低いもの）

- print / input
- if / for / while の基本構文
- 関数定義の基礎
- int / str / list の単純利用

---

## 📁 最終プロジェクト構成（tests 中心）

```text
learning-python-lab/
├── pyproject.toml
├── README.md
└── tests/
    ├── basics/                 # Pythonの基礎だが「簡単ではない」もの
    │   ├── data_model/
    │   ├── mutability/
    │   ├── typing/
    │   └── dataclass/
    │
    ├── core/                   # ← ★ ここにまとめる（basicsと同格）
    │   ├── collections/
    │   ├── error_handling/
    │   ├── interfaces/
    │   ├── generics_typing/
    │   ├── iterators_generators/
    │   ├── context_manager/
    │   ├── concurrency/
    │   ├── async/
    │   ├── io/
    │   └── architecture/
    │
    ├── ai/                     # ★ AI関連は独立
    │   ├── numpy/
    │   ├── pandas/
    │   ├── torch/
    │   ├── model_design/
    │   └── inference_pipeline/
    │
    └── ffi/                    # Phase2 / 低レイヤ
        ├── ctypes/
        └── cffi/
```

---

## 🧪 TDD 学習ルール

- 実装より先にテストを書く
- pytest 前提
- 1ファイル = 1テーマ
- 失敗ケースも必ず含める

---

## ▶ 実行方法

```bash
pytest
pytest tests/ai
```

---

## ✍ Code 生成用プロンプト

```text
あなたは Python の実務上級エンジニアです。
以下の条件で学習用コードを生成してください。

目的:
- Python のコア概念・設計思想を TDD スタイルで学習する

条件:
- pytest を使用
- tests 配下のみで完結
- 1ファイル = 1学習テーマ
- 実務・設計に直結する内容のみ扱う
+ Pythonコア実務知識は tests/core 配下に配置
- AI 関連は tests/ai 配下に配置

期待:
- テストコード中心
- 学習意図が分かるテスト名
- idiomatic Python
```

---

Happy Python Learning 🐍
