"""AI Book Chapter Summarizer - extractive TF scoring, key points, reading time."""
import re
from collections import Counter
STOP=set("the a an and or but of to in is was were are be been it its this that with as at by for on from he she they we you i not had has have his her their him them my your our me".split())

def sentences(text): return [s.strip() for s in re.split(r"(?<=[.!?])\s+",text.strip()) if len(s.split())>=4]
def words(text): return [w for w in re.findall(r"[a-z']+",text.lower()) if w not in STOP and len(w)>2]

def summarize(text,ratio=0.35):
    sents=sentences(text); freq=Counter(words(text))
    if not sents: return [],[],0
    scored=[]
    for i,s in enumerate(sents):
        ws=words(s); score=sum(freq[w] for w in ws)/max(1,len(ws))
        if i==0: score*=1.25            # opening sentence usually frames the chapter
        if any(k in s.lower() for k in ("because","therefore","finally","important","learned")): score*=1.15
        scored.append((score,i,s))
    keep=max(1,round(len(sents)*ratio))
    chosen=sorted(sorted(scored,reverse=True)[:keep],key=lambda x:x[1])
    keywords=[w for w,_ in freq.most_common(8)]
    return [s for _,_,s in chosen],keywords,len(text.split())

CHAPTER="""Aarav had always feared the deep river behind his village. Every morning he watched the
fishermen cross the river in small wooden boats, and he wondered how they stayed so calm.
His grandfather told him that courage grows slowly, like a seed in wet soil. One monsoon
evening, the river rose quickly and a young goat was trapped on a small island. Aarav knew
he had to act because nobody else was near the river bank. He tied a rope around a strong
tree and stepped carefully into the cold water. The current pushed against his legs, but
he remembered his grandfather's words and kept moving. Finally he reached the island,
lifted the frightened goat, and returned safely to the bank. The villagers praised Aarav,
yet he felt quiet inside. That night he understood an important truth: courage is not the
absence of fear, but action taken while fear is still present. From that day, Aarav helped
the fishermen every morning and learned the secrets of the river."""

if __name__=="__main__":
    summary,keywords,total=summarize(CHAPTER)
    print("AI Book Chapter Summarizer\n"+"="*52)
    print(f"Chapter: {total} words (~{max(1,round(total/200))} min read)")
    print(f"Keywords: {', '.join(keywords)}\n\nSummary ({len(summary)} key sentences, original order):")
    for s in summary: print(f"  - {s}")
    print("\nOne-line takeaway: " + (summary[-1] if summary else ""))
