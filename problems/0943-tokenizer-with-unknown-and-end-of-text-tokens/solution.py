import re

def tokenize(vocab, text, mode):
    """
    vocab: dict[str, int] containing '<|unk|>' and '<|endoftext|>'
    text: str (if mode='encode') or list[int] (if mode='decode')
    mode: 'encode' or 'decode'
    """
    vocab1={}
    for i,j in vocab.items():
        vocab1[j]=i 
    if mode=='encode':
        text=re.split(r'([,.:;?_!"()\']|--|\s)',text)
        preprocessed=[i if i in vocab else "<|unk|>" for i in text if i.strip()]
        ids=[vocab[i] for i in preprocessed]
        return ids 
    else:
        tokens=[vocab1[i] for i in text]
        s1=''.join([i+' ' for i in tokens])
        s1=re.sub(r'\s+([,.?!"():;\'])',r'\1',s1)
        return s1[:-1]
    pass