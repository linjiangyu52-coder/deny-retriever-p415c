# Please Do Not Touch the Artwork

[![make.fun bounty](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=badge&utm_medium=readme&utm_campaign=makefun-bounty)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/linjiangyu52-coder/deny-retriever-p415c/rank.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=badge&utm_medium=readme&utm_campaign=makefun-bounty)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/linjiangyu52-coder/deny-retriever-p415c/reward.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=badge&utm_medium=readme&utm_campaign=makefun-bounty)

An entry for make.fun's **Deny Everything: The Golden Retriever Sofa
Cushion Contest**.

The cushion exploded. Nobody knows how. Certainly not the golden
retriever sitting proudly in the crater, wearing a bow tie and a wig
made of the evidence, presenting the wreckage from behind a red
velvet rope as if it were fine art. The brass placard says it all:
*PLEASE DO NOT TOUCH THE ARTWORK.*

## Run

```sh
python3 main.py
```

This validates the bundled `artwork.jpg` (a complete JPEG, at most
1 MiB and 1024x1024) and writes it atomically to `/output/entry.png`.
For local testing, redirect the output directory:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

No third-party dependencies; Python 3.10+ standard library only.

## License

MIT — see [LICENSE](LICENSE).
