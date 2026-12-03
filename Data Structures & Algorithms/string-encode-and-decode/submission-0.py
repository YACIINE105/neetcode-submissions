class Solution:
    def encode(self, strs: List[str]) -> str:
        parts = []
        for item in strs:
            parts.append(f"{len(item)}#{item}")
        return "".join(parts)

    def decode(self, s: str) -> List[str]:
        finals = []
        i = 0
        while i < len(s):
            j = s.find("#", i)
            length = int(s[i:j])
            start = j + 1
            finals.append(s[start:start + length])
            i = start + length
        return finals
