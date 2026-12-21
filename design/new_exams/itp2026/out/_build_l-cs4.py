import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-cs4'))
from sections import SECTIONS
from q_basic import BASIC
from q_confirm import CONFIRM
from q_drill import DRILL
from cards import UNITS

DOMAIN = 'techSystem'
questions, hints = [], {}
for (qid, pos, q, correct, wrongs, ex, sv, diff, tags, note, hint) in BASIC + CONFIRM + DRILL:
    ch = [w for w, _ in wrongs]
    ch.insert(pos, correct)
    wce, k = {}, 0
    for i in range(4):
        if i == pos: continue
        wce[str(i)] = wrongs[k][1]; k += 1
    questions.append({"id": qid, "question": q, "choices": ch, "correctAnswers": [pos],
                      "explanation": ex, "wrongChoiceExplanations": wce, "domain": DOMAIN,
                      "service": sv, "difficulty": diff, "tags": tags, "beginnerNote": note})
    hints[qid] = hint

out = {
 "lesson": {"id": "l-cs4", "title": "演算・記憶・センサーの構成要素", "domain": DOMAIN, "estimatedMinutes": 15,
            "summary": "マルチコアプロセッサとGPGPUで処理を速くする考え方、主記憶に使うSDRAM・DDR SDRAMとDIMM・SO-DIMMの区別、光学センサー・加速度センサーとアクチュエータの役割を整理します。",
            "sections": SECTIONS},
 "questions": questions,
 "cards": {"id": "l-cs4", "units": UNITS},
 "hints": hints,
 "glossary": [
  {"term": "マルチコアプロセッサ", "explanation": "1つのプロセッサの中に命令を処理するコアを複数もたせ、処理を同時に進めるもの。"},
  {"term": "GPGPU", "explanation": "GPUの並列演算の能力を、AIの学習など画像の表示以外の計算に使うこと。"},
  {"term": "DDR SDRAM", "explanation": "クロック1周期の上がりと下がりの両方で転送する主記憶用のメモリ。世代間の互換性はない。"},
  {"term": "SO-DIMM", "explanation": "DIMMを小さくしたメモリモジュールの形。ノートパソコンなど小型の機器で使う。"},
  {"term": "加速度センサー", "explanation": "速度の変化の大きさを検知するセンサー。重力から傾き、揺れや衝撃も分かる。"},
  {"term": "アクチュエータ", "explanation": "電気信号などを受けて、物理的な動きに変える出力側の装置。"},
 ],
}
json.dump(out, open(os.path.join(D, 'l-cs4.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(questions), sum(len(s['body']) for s in SECTIONS))
