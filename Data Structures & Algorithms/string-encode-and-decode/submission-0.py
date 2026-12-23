class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for s in strs:
            result += str(len(s)) + "#" + s
        return result

    def decode(self, s: str) -> List[str]:
        result = s
        decoded = []
        while "#" in result:
            index = result.index("#")
            start = index + 1
            length = int(result[:index])
            end = start + length
            decoded.append(result[start : end])
            result = result[end :]

        return decoded

    



