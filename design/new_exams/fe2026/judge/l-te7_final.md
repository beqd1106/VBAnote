本文だけで解けた: 40/40

b-te7-02 | A | CHECKでもNULLを拒否でき、正解が2つある | 問題文を「一般に用いる制約」とし、×の理由も修正する。

l-te7 | C | 本文とカードはCHECKでNULLを拒否できないと断定。[PostgreSQL公式](https://www.postgresql.org/docs/current/ddl-constraints.html) | `CHECK (列 IS NOT NULL)`でも拒否できると補足する。