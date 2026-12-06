---
title: Examples
description: The 23 open-source repositories that *nanolize* has rewritten, with their sizes and checks.
---

*nanolize* has rewritten 23 open-source repositories in seven languages, from a TOML parser to Detectron2. Every nano repository is smaller than its original, and every frozen behavior check passes.

| | Repositories | Smaller on average | Frozen checks passing |
| --- | ---: | ---: | ---: |
| Full-repository rewrites, Python | 9 | 45.3% | 715 / 715 |
| More repositories, seven languages | 14 | 58.8% | 603 / 603 |

The nine are detectron2 and the last eight rows of the table below, from requests to python-dotenv. The 14 are the rows between them.

On Detectron2, coding agents that worked on the nano repository spent 36.5% fewer tokens to understand the code and 35.1% fewer to run it end to end than on the original.

## All 23 repositories

Each row links to the original and to its nano repository. The nano repositories are published under [`github.com/nanolize`](https://github.com/nanolize), and the [project page](https://nvlabs.github.io/nanolize/) shows several of them running beside their originals.

| Repository | Area | Language | Tokens | Checks | Scope |
| --- | --- | --- | ---: | ---: | --- |
| [detectron2](https://github.com/facebookresearch/detectron2) → [nano](https://github.com/nanolize/detectron2-nano) | Object detection | Python | −36.0% | 222/222 | All |
| [accelerate](https://github.com/huggingface/accelerate) → [nano](https://github.com/nanolize/accelerate-nano) | Distributed training | Python | −42.5% | 153/153 | All |
| [nerfstudio](https://github.com/nerfstudio-project/nerfstudio) → [nano](https://github.com/nanolize/nerfstudio-nano) | 3D reconstruction | Python | −48.5% | 28/28 | All |
| [llm-awq](https://github.com/mit-han-lab/llm-awq) → [nano](https://github.com/nanolize/llm-awq-nano) | LLM quantization | Python | −50.1% | 35/35 | All |
| [LongLive](https://github.com/NVlabs/LongLive) → [nano](https://github.com/nanolize/longlive-nano) | Video generation | Python | −72.3% | 36/36 | Selected |
| [DeepInfer](https://github.com/deepseek-ai/DeepInfer) → [nano](https://github.com/nanolize/deepinfer-nano) | LLM serving | Python | −19.8% | 47/47 | All |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) → [nano](https://github.com/nanolize/llama.cpp-nano) | LLM inference | C++ | −94.8% | 104/104 | Selected |
| [react](https://github.com/facebook/react) → [nano](https://github.com/nanolize/react-nano) | Web UI | JavaScript | −85.6% | 52/52 | Selected |
| [rea](https://github.com/morluto/rea) → [nano](https://github.com/nanolize/rea-nano) | Reverse engineering | TypeScript | −99.2% | 8/8 | Selected |
| [lz4](https://github.com/lz4/lz4) → [nano](https://github.com/nanolize/lz4-nano) | Compression | C | −60.7% | 31/31 | Selected |
| [httparse](https://github.com/seanmonstar/httparse) → [nano](https://github.com/nanolize/httparse-nano) | HTTP parsing | Rust | −45.7% | 22/22 | All |
| [uuid](https://github.com/google/uuid) → [nano](https://github.com/nanolize/uuid-nano) | Identifiers | Go | −62.0% | 53/53 | All |
| [nanoid](https://github.com/ai/nanoid) → [nano](https://github.com/nanolize/nanoid-nano) | ID generation | JavaScript | −62.4% | 6/6 | Selected |
| [superjson](https://github.com/flightcontrolhq/superjson) → [nano](https://github.com/nanolize/superjson-nano) | Serialization | TypeScript | −31.4% | 10/10 | All |
| [antfu/utils](https://github.com/antfu/utils) → [nano](https://github.com/nanolize/antfu-utils-nano) | Utilities | TypeScript | −47.6% | 18/18 | Selected |
| [requests](https://github.com/psf/requests) → [nano](https://github.com/nanolize/requests-nano) | HTTP client | Python | −40.1% | 101/101 | All |
| [click](https://github.com/pallets/click) → [nano](https://github.com/nanolize/click-nano) | Command-line interfaces | Python | −39.1% | 102/102 | All |
| [packaging](https://github.com/pypa/packaging) → [nano](https://github.com/nanolize/packaging-nano) | Python packaging | Python | −47.5% | 123/123 | All |
| [tqdm](https://github.com/tqdm/tqdm) → [nano](https://github.com/nanolize/tqdm-nano) | Progress bars | Python | −39.5% | 77/77 | All |
| [more-itertools](https://github.com/more-itertools/more-itertools) → [nano](https://github.com/nanolize/more-itertools-nano) | Iterator tools | Python | −59.2% | 10/10 | All |
| [bidict](https://github.com/jab/bidict) → [nano](https://github.com/nanolize/bidict-nano) | Data structures | Python | −51.7% | 53/53 | All |
| [tomli](https://github.com/hukkin/tomli) → [nano](https://github.com/nanolize/tomli-nano) | TOML parsing | Python | −46.7% | 17/17 | All |
| [python-dotenv](https://github.com/theskumar/python-dotenv) → [nano](https://github.com/nanolize/python-dotenv-nano) | Configuration | Python | −48.2% | 10/10 | All |

## How to read the table

| Column | Meaning |
| --- | --- |
| Tokens | The reduction from the original to the nano repository: source and configuration tokens for the nine Python rewrites, source tokens for the other 14. Tests, non-code files and files kept unchanged are not counted. On a `Selected` rewrite, the original's count includes the features that were not selected. |
| Checks | Frozen behavior checks that pass on the nano repository, out of those that pass on the original. Three checks of DeepInfer that fail on the original too are not counted. |
| Scope | `All`: the nano repository keeps every capability. `Selected`: it keeps a subset, chosen for the rewrite. |

To see what your own repository gives, follow the [quick start](quick-start.md).
