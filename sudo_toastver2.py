import random
import time
import tkinter as tk
import tkinter.ttk as ttk


WORDS = [
    ("国際連合安全保障理事会", "こくさいれんごうあんぜんほしょうりじかい"),
    ("人工知能倫理ガイドライン", "じんこうちのうりんりがいどらいん"),
    ("気候変動対策計画", "きこうへんどうたいさくけいかく"),
    ("高機能断熱住宅設計", "こうきのうだんねつじゅうたくせっけい"),
    ("超電導量子計算基盤", "ちょうでんどうりょうしけいさんきばん"),
    ("長期記憶強化練習", "ちょうききおくきょうかれんしゅう"),
    ("市場予測モデル最適化", "しじょうよそくもでるさいてきか"),
    ("顧客体験改善プロジェクト", "こきゃくたいけんかいぜんぷろじぇくと"),
    ("物流在庫管理システム", "ぶつりゅうざいこかんりしすてむ"),
    ("多言語翻訳品質評価基準", "たげんごほんやくひんしつひょうかきじゅん"),
    ("生産工程自動化推進計画", "せいさんこうていじどうかすいしんけいかく"),
    ("情報セキュリティ監査報告", "じょうほうせきゅりてぃかんさほうこく"),
    ("危機管理対応マニュアル", "ききかんりたいおうまにゅある"),
    ("事業継続計画策定指針", "じぎょうけいぞくけいかくさくていししん"),
    ("新製品開発要件定義書", "しんせいひんかいはつようけんていぎしょ"),
    ("技術移転プロセス改善", "ぎじゅついてんぷろせすかいぜん"),
    ("医療機器安全性評価報告", "いりょうききあんぜんせいひょうかほうこく"),
    ("教育カリキュラム改善提案", "きょういくかりきゅらむかいぜんていあん"),
    ("顧客問い合わせ対応手順書", "こきゃくといあわせたいおうてじゅんしょ"),
    ("高速通信網拡張計画", "こうそくつうしんもうかくちょうけいかく"),
    ("物流コスト削減施策検討", "ぶつりゅうこすとさくげんしさくけんとう"),
    ("品質保証体制強化指針", "ひんしつほしょうたいせいきょうかししん"),
    ("多拠点在宅勤務運用設計", "たきょてんざいたくきんむうんようせっけい"),
    ("人材育成プログラム評価", "じんざいいくせいぷろぐらむひょうか"),
    ("国際会議運営ガイドライン", "こくさいかいぎうんえいがいどらいん"),
    ("業務プロセス標準化計画", "ぎょうむぷろせすひょうじゅんかけいかく"),
    ("統計解析手法実践ガイド", "とうけいかいせきしゅほうじっせんがいど"),
    ("クラウド移行評価報告書", "くらうどいこうひょうかほうこくしょ"),
    ("機械学習モデル再学習計画", "きかいがくしゅうもでるさいがくしゅうけいかく"),
    ("契約条件見直し提案書", "けいやくじょうけんみなおしていあんしょ"),
    ("顧客満足度調査分析結果", "こきゃくまんぞくどちょうさぶんせきけっか"),
    ("安全衛生管理体制強化", "あんぜんえいせいかんりたいせいきょうか"),
    ("複合災害対策行動計画", "ふくごうさいがいたいさくこうどうけいかく"),
    ("生産性向上プロジェクト", "せいさんせいこうじょうぷろじぇくと"),
    ("税務コンプライアンス対応", "ぜいむこんぷらいあんすたいおう"),
    ("官民連携推進プログラム", "かんみんれんけいすいしんぷろぐらむ"),
    ("地域活性化施策提案書", "ちいきかっせいかしさくていあんしょ"),
    ("内部統制強化実施計画", "ないぶとうせいきょうかじっしけいかく"),
    ("公平性評価指標整備案", "こうへいせいひょうかしひょうせいびあん"),
    ("個人情報保護管理手順書", "こじんじょうほうほごかんりてじゅんしょ"),
    ("持続可能経営報告書案", "じぞくかのうけいえいほうこくしょあん"),
    ("国際物流規制対応指針", "こくさいぶつりゅうきせいたいおうししん"),
    ("品質検査基準改訂方針", "ひんしつけんさきじゅんかいていほうしん"),
    ("災害復旧手順最適化", "さいがいふっきゅうてじゅんさいてきか"),
    ("異常検知アルゴリズム評価", "いじょうけんちあるごりずむひょうか"),
    ("自然言語処理応用開発", "しぜんげんごしょりおうようかいはつ"),
    ("多要素認証導入計画", "たようそにんしょうどうにゅうけいかく"),
    ("安全運転支援システム設計", "あんぜんうんてんしえんしすてむせっけい"),
    ("研究開発投資効果分析", "けんきゅうかいはつとうしこうかぶんせき"),
    ("顧客行動分析基盤構築", "こきゃくこうどうぶんせききばんこうちく"),
    ("財務報告自動化運用設計", "ざいむほうこくじどうかうんようせっけい"),
    ("学術論文執筆ガイドライン", "がくじゅつろんぶんしっぴつがいどらいん"),
    ("新規事業評価プロセス設計", "しんきじぎょうひょうかぷろせすせっけい"),
    ("業務委託管理ガイドライン", "ぎょうむいたくかんりがいどらいん"),
    ("知的財産権管理方針", "ちてきざいさんけんかんりほうしん"),
    ("機密情報取り扱い手順書", "きみつじょうほうとりあつかいてじゅんしょ"),
    ("物流拠点再配置検討", "ぶつりゅうきょてんさいはいちけんとう"),
    ("法人向け提案書作成手順", "ほうじんむけていあんしょさくせいてじゅん"),
    ("海外拠点連携運用ガイド", "かいがいきょてんれんけいうんようがいど"),
    ("統合システム移行計画", "とうごうしすてむいこうけいかく"),
    ("生体認証活用セキュリティ", "せいたいにんしょうかつようせきゅりてぃ"),
    ("顧客満足度向上プラン", "こきゃくまんぞくどこうじょうぷらん"),
    ("製造ライン品質改善提案", "せいぞうらいんひんしつかいぜんていあん"),
    ("購買管理プロセス最適化", "こうばいかんりぷろせすさいてきか"),
    ("組織文化変革プログラム", "そしきぶんかへんかくぷろぐらむ"),
    ("顧客対応品質基準策定", "こきゃくたいおうひんしつきじゅんさくてい"),
    ("新入社員研修カリキュラム", "しんにゅうしゃいんけんしゅうかりきゅらむ"),
    ("国際税務リスク評価報告", "こくさいぜいむりすくひょうかほうこく"),
    ("物流追跡システム統合", "ぶつりゅうついせきしすてむとうごう"),
    ("医療現場業務改善提案", "いりょうげんばぎょうむかいぜんていあん"),
    ("地域防災訓練計画策定", "ちいきぼうさいくんれんけいかくさくてい"),
    ("気象災害リスク分析報告", "きしょうさいがいりすくぶんせきほうこく"),
]





KANA_MAP = {
    "あ": ["a"], "い": ["i"], "う": ["u"], "え": ["e"], "お": ["o"],
    "か": ["ka"], "き": ["ki"], "く": ["ku"], "け": ["ke"], "こ": ["ko"],
    "さ": ["sa"], "し": ["shi", "si"], "す": ["su"], "せ": ["se"], "そ": ["so"],
    "た": ["ta"], "ち": ["chi", "ti"], "つ": ["tsu", "tu"], "て": ["te"], "と": ["to"],
    "な": ["na"], "に": ["ni"], "ぬ": ["nu"], "ね": ["ne"], "の": ["no"],
    "は": ["ha"], "ひ": ["hi"], "ふ": ["fu", "hu"], "へ": ["he"], "ほ": ["ho"],
    "ま": ["ma"], "み": ["mi"], "む": ["mu"], "め": ["me"], "も": ["mo"],
    "や": ["ya"], "ゆ": ["yu"], "よ": ["yo"],
    "ら": ["ra"], "り": ["ri"], "る": ["ru"], "れ": ["re"], "ろ": ["ro"],
    "わ": ["wa"], "を": ["o", "wo"], "ん": ["n", "nn"],
    "が": ["ga"], "ぎ": ["gi"], "ぐ": ["gu"], "げ": ["ge"], "ご": ["go"],
    "ざ": ["za"], "じ": ["ji", "zi"], "ず": ["zu"], "ぜ": ["ze"], "ぞ": ["zo"],
    "だ": ["da"], "ぢ": ["ji", "di"], "づ": ["zu", "du"], "で": ["de"], "ど": ["do"],
    "ば": ["ba"], "び": ["bi"], "ぶ": ["bu"], "べ": ["be"], "ぼ": ["bo"],
    "ぱ": ["pa"], "ぴ": ["pi"], "ぷ": ["pu"], "ぺ": ["pe"], "ぽ": ["po"],
    "ぁ": ["a"], "ぃ": ["i"], "ぅ": ["u"], "ぇ": ["e"], "ぉ": ["o"],
    "ー": ["-"],
    "きゃ": ["kya"], "きゅ": ["kyu"], "きょ": ["kyo"],
    "ぎゃ": ["gya"], "ぎゅ": ["gyu"], "ぎょ": ["gyo"],
    "しゃ": ["sha", "sya"], "しゅ": ["shu", "syu"], "しょ": ["sho", "syo"],
    "じゃ": ["ja", "jya", "zya"], "じゅ": ["ju", "jyu", "zyu"], "じょ": ["jo", "jyo", "zyo"],
    "ちゃ": ["cha", "tya"], "ちゅ": ["chu", "tyu"], "ちょ": ["cho", "tyo"],
    "にゃ": ["nya"], "にゅ": ["nyu"], "にょ": ["nyo"],
    "ひゃ": ["hya"], "ひゅ": ["hyu"], "ひょ": ["hyo"],
    "びゃ": ["bya"], "びゅ": ["byu"], "びょ": ["byo"],
    "ぴゃ": ["pya"], "ぴゅ": ["pyu"], "ぴょ": ["pyo"],
    "みゃ": ["mya"], "みゅ": ["myu"], "みょ": ["myo"],
    "りゃ": ["rya"], "りゅ": ["ryu"], "りょ": ["ryo"],
    "ふぁ": ["fa"], "ふぃ": ["fi"], "ふぇ": ["fe"], "ふぉ": ["fo"],
    "てぃ": ["ti"], "でぃ": ["di"], "とぅ": ["tu"], "どぅ": ["du"],
    "ゔぁ": ["va"], "ゔぃ": ["vi"], "ゔぇ": ["ve"], "ゔぉ": ["vo"],
}


def split_kana(kana: str) -> list[str]:
    units: list[str] = []
    small = "ゃゅょぁぃぅぇぉ"
    i = 0
    while i < len(kana):
        ch = kana[i]
        if ch == "っ":
            units.append("っ")
            i += 1
            continue
        if i + 1 < len(kana) and kana[i + 1] in small:
            units.append(ch + kana[i + 1])
            i += 2
            continue
        units.append(ch)
        i += 1
    return units


def last_vowel(s: str, fallback: str) -> str:
    for ch in reversed(s):
        if ch in "aeiou":
            return ch
    return fallback


def options_for(unit: str, prev_vowel: str) -> list[str]:
    if unit == "ー":
        return [prev_vowel] if prev_vowel else ["-"]
    return KANA_MAP.get(unit, [""])


def normalize_romaji(s: str) -> str:
    return "".join(ch.lower() for ch in s if ch != " ")


def iter_options(units: list[str], idx: int, prev_vowel: str):
    unit = units[idx]
    if unit == "っ":
        if idx + 1 >= len(units):
            return []
        next_unit = units[idx + 1]
        opts = options_for(next_unit, prev_vowel)
        base = opts[0] if opts else ""
        out = []
        for opt in opts:
            if not opt:
                continue
            if opt[0] in "aeiou":
                continue
            doubled = opt[0] + opt
            out.append((doubled, opt[0], idx + 2, last_vowel(opt, prev_vowel)))
        return out

    opts = options_for(unit, prev_vowel)
    base = opts[0] if opts else ""
    out = []
    for opt in opts:
        out.append((opt, base, idx + 1, last_vowel(opt, prev_vowel)))
    return out


def is_valid_prefix(typed: str, units: list[str]) -> bool:
    typed = normalize_romaji(typed)
    memo: dict[tuple[int, int, str], bool] = {}

    def dfs(i: int, tpos: int, prev_vowel: str) -> bool:
        key = (i, tpos, prev_vowel)
        if key in memo:
            return memo[key]
        if tpos == len(typed):
            memo[key] = True
            return True
        if i >= len(units):
            memo[key] = False
            return False
        for opt, _base, ni, nv in iter_options(units, i, prev_vowel):
            remain = typed[tpos:]
            if opt.startswith(remain):
                memo[key] = True
                return True
            if remain.startswith(opt):
                if dfs(ni, tpos + len(opt), nv):
                    memo[key] = True
                    return True
        memo[key] = False
        return False

    return dfs(0, 0, "")


def is_complete_match(typed: str, units: list[str]) -> bool:
    typed = normalize_romaji(typed)
    memo: dict[tuple[int, int, str], bool] = {}

    def dfs(i: int, tpos: int, prev_vowel: str) -> bool:
        key = (i, tpos, prev_vowel)
        if key in memo:
            return memo[key]
        if i == len(units) and tpos == len(typed):
            memo[key] = True
            return True
        if i >= len(units) or tpos > len(typed):
            memo[key] = False
            return False
        for opt, _base, ni, nv in iter_options(units, i, prev_vowel):
            if typed.startswith(opt, tpos):
                if dfs(ni, tpos + len(opt), nv):
                    memo[key] = True
                    return True
        memo[key] = False
        return False

    return dfs(0, 0, "")


def max_canonical_prefix_len(typed: str, units: list[str]) -> int:
    typed = normalize_romaji(typed)
    memo: dict[tuple[int, int, str], int] = {}

    def dfs(i: int, tpos: int, prev_vowel: str) -> int:
        key = (i, tpos, prev_vowel)
        if key in memo:
            return memo[key]
        if tpos == len(typed) or i >= len(units):
            memo[key] = 0
            return 0
        best = 0
        for opt, base, ni, nv in iter_options(units, i, prev_vowel):
            remain = typed[tpos:]
            if opt.startswith(remain):
                best = max(best, 0)
                continue
            if remain.startswith(opt):
                cand = len(base) + dfs(ni, tpos + len(opt), nv)
                best = max(best, cand)
        memo[key] = best
        return best

    return dfs(0, 0, "")


def canonical_romaji_from_units(units: list[str], prev_vowel: str = "") -> str:
    out = []
    i = 0
    while i < len(units):
        unit = units[i]
        if unit == "っ" and i + 1 < len(units):
            next_opts = options_for(units[i + 1], prev_vowel)
            base = next_opts[0] if next_opts else ""
            if base and base[0] not in "aeiou":
                out.append(base[0])
            i += 1
            continue
        opts = options_for(unit, prev_vowel)
        base = opts[0] if opts else ""
        out.append(base)
        prev_vowel = last_vowel(base, prev_vowel)
        i += 1
    return "".join(out)


def canonical_romaji(word: str) -> str:
    return canonical_romaji_from_units(split_kana(word))


def build_romaji_for_prefix(typed: str, units: list[str]) -> str | None:
    typed = normalize_romaji(typed)

    def build(i: int, tpos: int, prev_vowel: str, built: str):
        if tpos == len(typed):
            return built + canonical_romaji_from_units(units[i:], prev_vowel)
        if i >= len(units):
            return None
        for opt, _base, ni, nv in iter_options(units, i, prev_vowel):
            remain = typed[tpos:]
            if opt.startswith(remain):
                return built + opt + canonical_romaji_from_units(units[ni:], nv)
            if remain.startswith(opt):
                res = build(ni, tpos + len(opt), nv, built + opt)
                if res is not None:
                    return res
        return None

    return build(0, 0, "", "")


class TypingApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Typing Task")
        self.root.configure(bg="#f7f7f7")
        self.root.geometry("900x420")

        self.started = False
        self.start_time = 0.0
        self.notify_shown = False
        self.current_word = ""
        self.current_units: list[str] = []
        self.current_canon = ""

        container = tk.Frame(root, bg="#f7f7f7")
        container.pack(fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        content = tk.Frame(container, bg="#f7f7f7")
        content.grid(row=0, column=0, sticky="nsew", pady=(90, 0))
        content.grid_columnconfigure(0, weight=1)

        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass
        style.configure(
            "Time.Horizontal.TProgressbar",
            troughcolor="#e6e6e6",
            background="#111",
            thickness=22
        )
        self.time_bar = ttk.Progressbar(
            content, style="Time.Horizontal.TProgressbar",
            maximum=1000, value=1000, length=520
        )
        self.time_bar.pack(anchor="center", pady=(8, 0))

        word_frame = tk.Frame(content, bg="#f7f7f7", bd=0)
        word_frame.pack(fill="x", padx=80, pady=(20, 12))

        self.romaji_text = tk.Text(
            word_frame, height=1, bd=0, bg="#f7f7f7",
            font=("Helvetica", 24)
        )
        self.romaji_text.tag_configure("center", justify="center")
        self.romaji_text.tag_configure("ok", foreground="#1b7f3a", justify="center")
        self.romaji_text.tag_configure("rest", foreground="#111", justify="center")
        self.romaji_text.config(state="disabled")
        self.romaji_text.pack(fill="x", padx=12, pady=(10, 2))

        self.kana_reading = tk.Label(
            word_frame, text="Enterで開始", bg="#f7f7f7", fg="#666",
            font=("Helvetica", 20)
        )
        self.kana_reading.pack(fill="x", padx=12, pady=(0, 4))

        self.kana_label = tk.Label(
            word_frame, text="Enterで開始", bg="#f7f7f7", fg="#111",
            font=("Helvetica", 36, "bold")
        )
        self.kana_label.pack(fill="x", padx=12, pady=(0, 10))

        vcmd = (root.register(self.on_validate), "%P")
        self.entry = tk.Entry(
            content, font=("Helvetica", 26), validate="key",
            validatecommand=vcmd
        )
        self.entry.pack(fill="x", padx=80, pady=(8, 0))
        self.entry.config(justify="center")
        self.entry.config(state="disabled")
        self.entry.bind("<KeyRelease>", self.on_input)
        root.bind("<Return>", self.on_start)

        self.toast = tk.Frame(root, bg="#f8d7da")
        self.toast_title = tk.Label(
            self.toast, text="通知", bg="#f8d7da", fg="#842029",
            font=("Helvetica", 12, "bold")
        )
        self.toast_msg = tk.Label(
            self.toast,
            text="ロボットがエラーを発生しました。タスクを引き継いでください",
            bg="#f8d7da", fg="#842029", font=("Helvetica", 17), wraplength=800, justify="left"
        )
        self.toast_title.pack(anchor="w", padx=14, pady=(12, 2))
        self.toast_msg.pack(anchor="w", padx=14, pady=(0, 12))
        self.toast_close = tk.Button(
            self.toast, text="閉じる", font=("Helvetica", 12),
            command=self.hide_toast, bd=0, padx=12, pady=6,
            bg="#f8d7da", fg="#842029", activebackground="#f1c0c6", activeforeground="#842029"
        )
        self.toast_close.pack(anchor="e", padx=14, pady=(0, 12))

    def show_toast(self):
        self.toast.place(relx=1.0, x=-2, y=8, anchor="ne")

    def hide_toast(self):
        self.toast.place_forget()

    def pick_word(self):
        display, reading = random.choice(WORDS)
        self.current_word = reading
        self.current_units = split_kana(self.current_word)
        self.current_canon = canonical_romaji(self.current_word)
        self.kana_reading.config(text=reading)
        self.kana_label.config(text=display)
        self.render_romaji("")

    def render_romaji(self, typed: str):
        romaji = build_romaji_for_prefix(typed, self.current_units) or self.current_canon
        ok_len = min(len(normalize_romaji(typed)), len(romaji))
        ok = romaji[:ok_len]
        rest = romaji[ok_len:]
        self.romaji_text.config(state="normal")
        self.romaji_text.delete("1.0", "end")
        self.romaji_text.insert("end", ok, ("ok", "center"))
        self.romaji_text.insert("end", rest, ("rest", "center"))
        self.romaji_text.config(state="disabled")

    def on_validate(self, proposed: str) -> bool:
        if not self.started:
            return False
        if proposed == "":
            self.render_romaji("")
            return True
        if is_valid_prefix(proposed, self.current_units):
            return True
        self.root.bell()
        return False

    def on_input(self, _event=None):
        if not self.started:
            return
        typed = self.entry.get()
        self.render_romaji(typed)
        if is_complete_match(typed, self.current_units):
            self.entry.delete(0, "end")
            self.pick_word()

    def on_start(self, _event=None):
        if self.started:
            return
        self.started = True
        self.start_time = time.time()
        self.notify_shown = False
        self.entry.config(state="normal")
        self.entry.delete(0, "end")
        self.pick_word()
        self.entry.focus_set()
        self.tick()

    def tick(self):
        if not self.started:
            return
        elapsed = time.time() - self.start_time
        remain = max(0.0, 100.0 - elapsed)
        self.time_bar["value"] = max(0, min(1000, int(remain * 10)))
        if not self.notify_shown and elapsed >= 30.0:
            self.notify_shown = True
            self.show_toast()
        if remain <= 0.0:
            self.started = False
            self.entry.config(state="disabled")
            self.kana_label.config(text="終了")
            return
        self.root.after(100, self.tick)


def main():
    root = tk.Tk()
    TypingApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
