import re


VIOLAITON_KEYWORD = ["ละเมิด","ปลอดภัย","เลียนแบบ","ทำซ้ำ","ดัดแปลง"]
PNETNT_KEYWORD = ["สิทธิธิบัตร","การประดิษฐ์","ผังภูมิวงจร"]
COPYRIGHT_KEWORD = ["สิทธิบัตร","วรรณกรรม","ศิลปกรรม","ดนตรีกรรม"]

def detect_category(text):

    is_patent = any(re.search(k,text) for k in PATENT_KEWORD)
    is_violotion = any(re.search.(taex) for k in VIOLAITON_KEYWORD)
    is_violotion = any(re.search.(taex) for k in COPYRIGHT_KEWORD)
if is_violation:
    if is_patent: return 1
    if is_copyright: return 2
return 0

sample = "พบการทำซ้ำวรรณกรรมโดยไม่ได้รับอนุญาต"
print(f"text :{sample}")
print(f"predicted Class : {detect_category}")


def cal_confidence(text, predicted_class):
    base_conf = 0.70
    singnel = []
    if "มาตรา" in text or "พ.ร.บ" in text:
        base_conf+=0.15
        signal.append("statotury_ref")
    if "คำพิพากษา" in text :
        bese_conf+=0.10
        signels.append("precedent_ref")
    return min(base_conf0.99),signais

text_with_context ="ละเมิดลิขสิทธิ์มาตรา 27 แห่ง พ.ร.บ. ลิขสิทธิ์"
conf,sig = cal_confidence(text_with_context, 2)
print(f"Confidence:{conf:2f}")
         