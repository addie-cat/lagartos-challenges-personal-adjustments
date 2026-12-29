"""Source of the new challenges' texts in the 12 game languages.

Run: python tools/new_texts.py  -> rewrites the generated region of LagartosChallenges/Translations.cs
(between the "// <generated>" and "// </generated>" markers). Edit the texts here, not in the .cs file.
"""
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
TARGET = os.path.join(ROOT, "LagartosChallenges", "Translations.cs")
LANGS = ["fr", "it", "de", "es", "pt", "tr", "ru", "ja", "ko", "zhcn", "zhtw"]

# (C# constant prefix, english title, english description, {lang: (title, description)})
TEXTS = [
    ("NoFirstTurnKill", "No First Turn Kill",
     "No battle can be won or lost on anyone's first turn.", {
         "fr": ("Pas de victoire au premier tour", "Aucun combat ne se gagne ni ne se perd au premier tour."),
         "it": ("Niente vittoria al primo turno", "Nessuna battaglia si vince o si perde al primo turno."),
         "de": ("Kein Sieg im ersten Zug", "Kein Kampf wird im ersten Zug gewonnen oder verloren."),
         "es": ("Sin victoria en el primer turno", "Ningún combate se gana ni se pierde en el primer turno."),
         "pt": ("Sem vitória no primeiro turno", "Nenhuma batalha é vencida ou perdida no primeiro turno."),
         "tr": ("İlk Turda Zafer Yok", "Hiçbir savaş ilk turda kazanılamaz ya da kaybedilemez."),
         "ru": ("Без победы в первый ход", "Бой нельзя выиграть или проиграть в первый ход."),
         "ja": ("初手決着禁止", "最初のターンではバトルの勝敗はつかない。"),
         "ko": ("첫 턴 결판 금지", "첫 턴에는 전투의 승패가 나지 않는다."),
         "zhcn": ("禁止首回合决胜", "第一回合无法决出战斗胜负。"),
         "zhtw": ("禁止首回合決勝", "第一回合無法決出戰鬥勝負。"),
     }),
    ("NoPhaseTurnKill", "No Phase Turn Kill",
     "No boss phase can be won or lost on its first turn.", {
         "fr": ("Pas de victoire au premier tour de phase", "Aucune phase de boss ne se gagne ni ne se perd à son premier tour."),
         "it": ("Niente vittoria al primo turno di fase", "Nessuna fase del boss si vince o si perde al primo turno."),
         "de": ("Kein Sieg im ersten Phasenzug", "Keine Bossphase wird im ersten Zug gewonnen oder verloren."),
         "es": ("Sin victoria en el primer turno de fase", "Ninguna fase de jefe se gana ni se pierde en su primer turno."),
         "pt": ("Sem vitória no primeiro turno da fase", "Nenhuma fase de chefe é vencida ou perdida no primeiro turno."),
         "tr": ("Aşamanın İlk Turunda Zafer Yok", "Hiçbir patron aşaması ilk turunda kazanılamaz ya da kaybedilemez."),
         "ru": ("Без победы в первый ход фазы", "Фазу босса нельзя выиграть или проиграть в первый ход."),
         "ja": ("フェーズ初手決着禁止", "ボスのフェーズの最初のターンでは勝敗はつかない。"),
         "ko": ("페이즈 첫 턴 결판 금지", "보스 페이즈 첫 턴에는 승패가 나지 않는다."),
         "zhcn": ("禁止阶段首回合决胜", "首领阶段的第一回合无法决出胜负。"),
         "zhtw": ("禁止階段首回合決勝", "首領階段的第一回合無法決出勝負。"),
     }),
    ("CanineOnly", "Canine Only", "Only Canine cards are offered to you.", {
        "fr": ("Canidés uniquement", "On ne vous propose que des cartes Canidé."),
        "it": ("Solo canidi", "Ti vengono offerte solo carte Canide."),
        "de": ("Nur Hunde", "Dir werden nur Hunde-Karten angeboten."),
        "es": ("Solo caninos", "Solo se te ofrecen cartas Canino."),
        "pt": ("Só Caninos", "Só lhe oferecem cartas Canino."),
        "tr": ("Yalnızca Köpekgiller", "Sana yalnızca Köpekgil kartları sunulur."),
        "ru": ("Только псовые", "Вам предлагают только карты псовых."),
        "ja": ("イヌ科のみ", "提示されるのはイヌ科のカードだけ。"),
        "ko": ("갯과만", "갯과 카드만 제시된다."),
        "zhcn": ("仅限犬科", "只会向你提供犬科卡牌。"),
        "zhtw": ("僅限犬科", "只會向你提供犬科卡牌。"),
    }),
    ("AvianOnly", "Avian Only", "Only Avian cards are offered to you.", {
        "fr": ("Oiseaux uniquement", "On ne vous propose que des cartes Oiseau."),
        "it": ("Solo uccelli", "Ti vengono offerte solo carte Uccello."),
        "de": ("Nur Vögel", "Dir werden nur Vogel-Karten angeboten."),
        "es": ("Solo aves", "Solo se te ofrecen cartas Ave."),
        "pt": ("Só Aves", "Só lhe oferecem cartas Ave."),
        "tr": ("Yalnızca Kuşlar", "Sana yalnızca Kuş kartları sunulur."),
        "ru": ("Только птицы", "Вам предлагают только карты птиц."),
        "ja": ("鳥類のみ", "提示されるのは鳥類のカードだけ。"),
        "ko": ("조류만", "조류 카드만 제시된다."),
        "zhcn": ("仅限鸟类", "只会向你提供鸟类卡牌。"),
        "zhtw": ("僅限鳥類", "只會向你提供鳥類卡牌。"),
    }),
    ("InsectOnly", "Insect Only", "Only Insect cards are offered to you.", {
        "fr": ("Insectes uniquement", "On ne vous propose que des cartes Insecte."),
        "it": ("Solo insetti", "Ti vengono offerte solo carte Insetto."),
        "de": ("Nur Insekten", "Dir werden nur Insekten-Karten angeboten."),
        "es": ("Solo insectos", "Solo se te ofrecen cartas Insecto."),
        "pt": ("Só Insetos", "Só lhe oferecem cartas Inseto."),
        "tr": ("Yalnızca Böcekler", "Sana yalnızca Böcek kartları sunulur."),
        "ru": ("Только насекомые", "Вам предлагают только карты насекомых."),
        "ja": ("昆虫のみ", "提示されるのは昆虫のカードだけ。"),
        "ko": ("곤충만", "곤충 카드만 제시된다."),
        "zhcn": ("仅限昆虫", "只会向你提供昆虫卡牌。"),
        "zhtw": ("僅限昆蟲", "只會向你提供昆蟲卡牌。"),
    }),
    ("ReptileOnly", "Reptile Only", "Only Reptile cards are offered to you.", {
        "fr": ("Reptiles uniquement", "On ne vous propose que des cartes Reptile."),
        "it": ("Solo rettili", "Ti vengono offerte solo carte Rettile."),
        "de": ("Nur Reptilien", "Dir werden nur Reptilien-Karten angeboten."),
        "es": ("Solo reptiles", "Solo se te ofrecen cartas Reptil."),
        "pt": ("Só Répteis", "Só lhe oferecem cartas Réptil."),
        "tr": ("Yalnızca Sürüngenler", "Sana yalnızca Sürüngen kartları sunulur."),
        "ru": ("Только рептилии", "Вам предлагают только карты рептилий."),
        "ja": ("爬虫類のみ", "提示されるのは爬虫類のカードだけ。"),
        "ko": ("파충류만", "파충류 카드만 제시된다."),
        "zhcn": ("仅限爬行类", "只会向你提供爬行类卡牌。"),
        "zhtw": ("僅限爬行類", "只會向你提供爬行類卡牌。"),
    }),
    ("HoovedOnly", "Hooved Only", "Only Hooved cards are offered to you.", {
        "fr": ("Ongulés uniquement", "On ne vous propose que des cartes Ongulé."),
        "it": ("Solo ungulati", "Ti vengono offerte solo carte Ungulato."),
        "de": ("Nur Huftiere", "Dir werden nur Huftier-Karten angeboten."),
        "es": ("Solo ungulados", "Solo se te ofrecen cartas Ungulado."),
        "pt": ("Só Cascos", "Só lhe oferecem cartas com Cascos."),
        "tr": ("Yalnızca Toynaklılar", "Sana yalnızca Toynaklı kartları sunulur."),
        "ru": ("Только копытные", "Вам предлагают только карты копытных."),
        "ja": ("有蹄類のみ", "提示されるのは有蹄類のカードだけ。"),
        "ko": ("발굽 동물만", "발굽 동물 카드만 제시된다."),
        "zhcn": ("仅限有蹄类", "只会向你提供有蹄类卡牌。"),
        "zhtw": ("僅限有蹄類", "只會向你提供有蹄類卡牌。"),
    }),
    ("NoTribeOnly", "No Tribe Only", "Only cards without a tribe are offered to you.", {
        "fr": ("Sans tribu uniquement", "On ne vous propose que des cartes sans tribu."),
        "it": ("Solo senza tribù", "Ti vengono offerte solo carte senza tribù."),
        "de": ("Nur ohne Stamm", "Dir werden nur Karten ohne Stamm angeboten."),
        "es": ("Solo sin tribu", "Solo se te ofrecen cartas sin tribu."),
        "pt": ("Só Sem Tribo", "Só lhe oferecem cartas sem tribo."),
        "tr": ("Yalnızca Kabilesizler", "Sana yalnızca kabilesi olmayan kartlar sunulur."),
        "ru": ("Только без племени", "Вам предлагают только карты без племени."),
        "ja": ("種族なしのみ", "提示されるのは種族のないカードだけ。"),
        "ko": ("부족 없음만", "부족이 없는 카드만 제시된다."),
        "zhcn": ("仅限无族群", "只会向你提供没有族群的卡牌。"),
        "zhtw": ("僅限無族群", "只會向你提供沒有族群的卡牌。"),
    }),
]


def skip(key, title, desc, tr):
    """Entry for a 'No X' event challenge; tr maps lang -> (title, description)."""
    return (key, title, desc, tr)


TEXTS += [
    skip("NoBoneAltar", "No Bone Altar", "The bone altar does nothing.", {
        "fr": ("Pas d'autel d'os", "L'autel d'os ne fait rien."), "it": ("Niente altare d'ossa", "L'altare d'ossa non fa nulla."),
        "de": ("Kein Knochenaltar", "Der Knochenaltar bewirkt nichts."), "es": ("Sin altar de huesos", "El altar de huesos no hace nada."),
        "pt": ("Sem Altar de Ossos", "O altar de ossos não faz nada."), "tr": ("Kemik Sunağı Yok", "Kemik sunağı hiçbir şey yapmaz."),
        "ru": ("Без костяного алтаря", "Костяной алтарь ничего не делает."), "ja": ("骨の祭壇なし", "骨の祭壇は何もしない。"),
        "ko": ("뼈 제단 없음", "뼈 제단은 아무것도 하지 않는다."), "zhcn": ("没有骨祭坛", "骨祭坛毫无作用。"), "zhtw": ("沒有骨祭壇", "骨祭壇毫無作用。"),
    }),
    skip("NoMysteriousStones", "No Mysterious Stones", "The mysterious stones do nothing.", {
        "fr": ("Pas de pierres mystérieuses", "Les pierres mystérieuses ne font rien."), "it": ("Niente pietre misteriose", "Le pietre misteriose non fanno nulla."),
        "de": ("Keine mysteriösen Steine", "Die mysteriösen Steine bewirken nichts."), "es": ("Sin piedras misteriosas", "Las piedras misteriosas no hacen nada."),
        "pt": ("Sem Pedras Misteriosas", "As pedras misteriosas não fazem nada."), "tr": ("Gizemli Taşlar Yok", "Gizemli taşlar hiçbir şey yapmaz."),
        "ru": ("Без таинственных камней", "Таинственные камни ничего не делают."), "ja": ("謎の石なし", "謎の石は何もしない。"),
        "ko": ("신비한 돌 없음", "신비한 돌은 아무것도 하지 않는다."), "zhcn": ("没有神秘石头", "神秘石头毫无作用。"), "zhtw": ("沒有神秘石頭", "神秘石頭毫無作用。"),
    }),
    skip("NoMycologists", "No Mycologists", "The Mycologists do nothing.", {
        "fr": ("Pas de mycologues", "Les mycologues ne font rien."), "it": ("Niente micologi", "I micologi non fanno nulla."),
        "de": ("Keine Mykologen", "Die Mykologen bewirken nichts."), "es": ("Sin micólogos", "Los micólogos no hacen nada."),
        "pt": ("Sem Micologistas", "Os micologistas não fazem nada."), "tr": ("Mantarbilimciler Yok", "Mantarbilimciler hiçbir şey yapmaz."),
        "ru": ("Без микологов", "Микологи ничего не делают."), "ja": ("菌類学者なし", "菌類学者は何もしない。"),
        "ko": ("균류학자 없음", "균류학자는 아무것도 하지 않는다."), "zhcn": ("没有真菌学家", "真菌学家毫无作用。"), "zhtw": ("沒有真菌學家", "真菌學家毫無作用。"),
    }),
    skip("NoDeckTrial", "No Deck Trial", "Deck trials do nothing.", {
        "fr": ("Pas d'épreuve de deck", "Les épreuves de deck ne font rien."), "it": ("Niente prove del mazzo", "Le prove del mazzo non fanno nulla."),
        "de": ("Keine Deckprüfung", "Deckprüfungen bewirken nichts."), "es": ("Sin pruebas de mazo", "Las pruebas de mazo no hacen nada."),
        "pt": ("Sem Prova do Baralho", "As provas do baralho não fazem nada."), "tr": ("Deste Sınavı Yok", "Deste sınavları hiçbir şey yapmaz."),
        "ru": ("Без испытаний колоды", "Испытания колоды ничего не делают."), "ja": ("デッキの試練なし", "デッキの試練は何もしない。"),
        "ko": ("덱 시험 없음", "덱 시험은 아무것도 하지 않는다."), "zhcn": ("没有牌组试炼", "牌组试炼毫无作用。"), "zhtw": ("沒有牌組試煉", "牌組試煉毫無作用。"),
    }),
    skip("NoConsumables", "No Consumables", "Item packs give you nothing.", {
        "fr": ("Pas de consommables", "Les sacs d'objets ne vous donnent rien."), "it": ("Niente consumabili", "Gli zaini di oggetti non ti danno nulla."),
        "de": ("Keine Verbrauchsgüter", "Gegenstandsbeutel geben dir nichts."), "es": ("Sin consumibles", "Las mochilas de objetos no te dan nada."),
        "pt": ("Sem Consumíveis", "As mochilas de itens não lhe dão nada."), "tr": ("Sarf Malzemesi Yok", "Eşya çantaları sana hiçbir şey vermez."),
        "ru": ("Без расходников", "Сумки с предметами ничего не дают."), "ja": ("消耗品なし", "アイテムの袋からは何も得られない。"),
        "ko": ("소모품 없음", "아이템 꾸러미는 아무것도 주지 않는다."), "zhcn": ("没有消耗品", "物品背包什么也不给你。"), "zhtw": ("沒有消耗品", "物品背包什麼也不給你。"),
    }),
    skip("NoCampfire", "No Campfire", "Campfires do nothing.", {
        "fr": ("Pas de feu de camp", "Les feux de camp ne font rien."), "it": ("Niente falò", "I falò non fanno nulla."),
        "de": ("Kein Lagerfeuer", "Lagerfeuer bewirken nichts."), "es": ("Sin hogueras", "Las hogueras no hacen nada."),
        "pt": ("Sem Fogueira", "As fogueiras não fazem nada."), "tr": ("Kamp Ateşi Yok", "Kamp ateşleri hiçbir şey yapmaz."),
        "ru": ("Без костра", "Костры ничего не делают."), "ja": ("焚き火なし", "焚き火は何もしない。"),
        "ko": ("모닥불 없음", "모닥불은 아무것도 하지 않는다."), "zhcn": ("没有篝火", "篝火毫无作用。"), "zhtw": ("沒有篝火", "篝火毫無作用。"),
    }),
    skip("NoBuyPelts", "No Buy Pelts", "The Trapper does nothing.", {
        "fr": ("Pas d'achat de fourrures", "Le Trappeur ne fait rien."), "it": ("Niente acquisto di pelli", "Il Cacciatore non fa nulla."),
        "de": ("Kein Fellkauf", "Der Fallensteller bewirkt nichts."), "es": ("Sin comprar pieles", "El Trampero no hace nada."),
        "pt": ("Sem Comprar Peles", "O Caçador não faz nada."), "tr": ("Post Satın Alma Yok", "Tuzakçı hiçbir şey yapmaz."),
        "ru": ("Без покупки шкур", "Охотник ничего не делает."), "ja": ("皮の購入なし", "罠師は何もしない。"),
        "ko": ("가죽 구매 없음", "덫사냥꾼은 아무것도 하지 않는다."), "zhcn": ("没有购买皮草", "猎人毫无作用。"), "zhtw": ("沒有購買皮草", "獵人毫無作用。"),
    }),
    skip("NoTradePelts", "No Trade Pelts", "The Trader does nothing.", {
        "fr": ("Pas d'échange de fourrures", "Le Marchand ne fait rien."), "it": ("Niente scambio di pelli", "Il Mercante non fa nulla."),
        "de": ("Kein Felltausch", "Der Händler bewirkt nichts."), "es": ("Sin trueque de pieles", "El Comerciante no hace nada."),
        "pt": ("Sem Trocar Peles", "O Comerciante não faz nada."), "tr": ("Post Takası Yok", "Tüccar hiçbir şey yapmaz."),
        "ru": ("Без обмена шкур", "Торговец ничего не делает."), "ja": ("皮の取引なし", "商人は何もしない。"),
        "ko": ("가죽 거래 없음", "상인은 아무것도 하지 않는다."), "zhcn": ("没有交易皮草", "商人毫无作用。"), "zhtw": ("沒有交易皮草", "商人毫無作用。"),
    }),
]


def cs(s):
    """C# string literal."""
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def generate():
    """Builds the constants and the dictionary entries as C# source."""
    consts, entries = [], []
    for key, title, desc, tr in TEXTS:
        assert set(tr) == set(LANGS), key
        consts.append(f"        /// <summary>{title} challenge title. Also part of the challenge id, so never change it.</summary>\n"
                      f"        public const string {key}Title = {cs(title)};\n\n"
                      f"        /// <summary>{title} challenge description.</summary>\n"
                      f"        public const string {key}Description = {cs(desc)};\n")
        for idx, name in ((0, "Title"), (1, "Description")):
            body = "".join(f"                    [{cs(l)}] = {cs(tr[l][idx])},\n" for l in LANGS)
            entries.append(f"                [{key}{name}] = new Dictionary<string, string>\n                {{\n{body}                }},\n")
    return "\n".join(consts), "".join(entries)


def main():
    src = open(TARGET, encoding="utf-8").read()
    consts, entries = generate()
    src = re.sub(r"( *// <generated-constants>[^\n]*\n).*?( *// </generated-constants>)", lambda m: m.group(1) + consts + m.group(2), src, flags=re.S)
    src = re.sub(r"( *// <generated-entries>[^\n]*\n).*?( *// </generated-entries>)", lambda m: m.group(1) + entries + m.group(2), src, flags=re.S)
    open(TARGET, "w", encoding="utf-8").write(src)
    print(f"wrote {len(TEXTS)} challenges' texts")


if __name__ == "__main__":
    main()
