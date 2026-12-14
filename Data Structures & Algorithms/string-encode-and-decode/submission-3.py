class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        length = len(s)

        while i<length:

            pos = s.index("#", i)
            size = int(s[i:pos])
            res.append(s[pos+1: pos+size+1])
            i = size + 1 + pos
        return res