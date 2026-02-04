import streamlit as st
import random
import time

# --- 設定：褒め言葉のリスト ---
PRAISE_MESSAGES = {
    "normal": [
        "えらい！天才！",
        "さすが、仕事が早い！",
        "あなたがいてくれてよかった",
        "呼吸してるだけでえらい！",
        "完璧な仕事ぶりです！"
    ],
    "rare": [
        "歴史に残る偉業を達成しました！",
        "国民栄誉賞レベルの活躍です！",
        "輝きすぎて直視できません！",
        "全米がスタンディングオベーション！"
    ],
    "super_rare": [
        "もはや神の御業（みわざ）...！",
        "圧倒的感謝...っ！",
        "あなたは人類の宝です！！！"
    ]
}

# --- アプリのタイトル ---
st.title("🎉 全肯定ToDoリスト")
st.write("タスクを完了して、自己肯定感を爆上げしましょう。")

# --- セッション状態の初期化（タスクリストを保存するため） ---
if 'tasks' not in st.session_state:
    st.session_state.tasks = []
if 'last_praise' not in st.session_state:
    st.session_state.last_praise = ""

# --- タスク追加エリア ---
with st.form("add_task_form", clear_on_submit=True):
    col1, col2 = st.columns([3, 1])
    with col1:
        new_task = st.text_input("新しいタスクを入力", placeholder="例：ゴミ捨て、メール返信")
    with col2:
        submitted = st.form_submit_button("追加する")
    
    if submitted and new_task:
        st.session_state.tasks.append(new_task)
        st.success(f"タスク「{new_task}」を追加しました！やる気があるだけで偉い！")

# --- 褒め言葉の表示エリア ---
if st.session_state.last_praise:
    st.info(st.session_state.last_praise)

st.divider() # 区切り線

# --- タスクリスト表示エリア ---
if not st.session_state.tasks:
    st.write("現在タスクはありません。ゆっくり休みましょう🍵")
else:
    # タスクごとに表示
    for i, task in enumerate(st.session_state.tasks):
        col_text, col_btn = st.columns([4, 1])
        
        # タスク名を表示
        col_text.markdown(f"### ⬜ {task}")
        
        # 完了ボタン
        if col_btn.button("完了！", key=f"btn_{i}"):
            # 1. タスクを削除
            del st.session_state.tasks[i]
            
            # 2. 確率で褒め言葉と演出を決定（ノーマル80%, レア15%, スーパーレア5%）
            rand_val = random.randint(1, 100)
            
            if rand_val <= 80: # ノーマル
                praise = random.choice(PRAISE_MESSAGES["normal"])
                st.toast(praise, icon="👍") # 右下にひょこっと出る通知
            
            elif rand_val <= 95: # レア
                praise = random.choice(PRAISE_MESSAGES["rare"])
                st.balloons() # 風船が飛ぶエフェクト
                time.sleep(1) # 余韻
            
            else: # スーパーレア
                praise = random.choice(PRAISE_MESSAGES["super_rare"])
                st.snow() # 雪（紙吹雪）が降るエフェクト
                st.balloons() # 風船も飛ばす豪華仕様
            
            # メッセージを保存して画面更新
            st.session_state.last_praise = f"🎊 {praise}"
            st.rerun()