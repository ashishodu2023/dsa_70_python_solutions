"""Evaluate Reverse Polish Notation
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def eval_rpn(tokens: List[str]) -> int:
    st = []
    for t in tokens:
        if t in {"+","-","*","/"}:
            b = st.pop()
            a = st.pop()
            if t == "+":
                st.append(a + b)
            elif t == "-":
                st.append(a - b)
            elif t == "*":
                st.append(a * b)
            else:
                st.append(int(a / b))  # truncate toward 0
        else:
            st.append(int(t))
    return st[-1]

if __name__ == "__main__":
    print(eval_rpn(["2","1","+","3","*"]))
