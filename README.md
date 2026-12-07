<p>
<picture><img src="docs/assets/readme/hero/top.gif" width="100%" align="top"
  alt="nanolize Code with Agents. One line in a terminal: an agent (claude, codex, gemini, deepseek), nanolize, a repository."></picture><picture><img src="docs/assets/readme/hero/row-left.png" width="6.77%" align="top"
  alt=""></picture><a href="https://nvlabs.github.io/nanolize/"><picture><img src="docs/assets/readme/hero/project-page.png" width="13.645%" align="top"
  alt="Project page"></picture></a><picture><img src="docs/assets/readme/hero/gap-1.png" width="0.937%" align="top"
  alt=""></picture><a href="https://youtu.be/xcmsp6PqqwI"><picture><img src="docs/assets/readme/hero/video.png" width="8.854%" align="top"
  alt="Video"></picture></a><picture><img src="docs/assets/readme/hero/gap-2.png" width="0.937%" align="top"
  alt=""></picture><a href="https://nvlabs.github.io/nanolize/doc"><picture><img src="docs/assets/readme/hero/document.png" width="12.031%" align="top"
  alt="Document"></picture></a><picture><img src="docs/assets/readme/hero/gap-3.png" width="0.937%" align="top"
  alt=""></picture><a href="#quick-start"><picture><img src="docs/assets/readme/hero/quick-start.png" width="12.5%" align="top"
  alt="Quick start"></picture></a><picture><img src="docs/assets/readme/hero/gap-4.png" width="0.989%" align="top"
  alt=""></picture><a href="https://github.com/NVlabs/nanolize/blob/main/tech_report_nanolize.pdf"><picture><img src="docs/assets/readme/hero/tech-report.png" width="13.177%" align="top"
  alt="Tech Report"></picture></a><picture><img src="docs/assets/readme/hero/gap-5.png" width="0.937%" align="top"
  alt=""></picture><a href="https://discord.gg/dfVuTAB4GD"><picture><img src="docs/assets/readme/hero/discord.png" width="10.156%" align="top"
  alt="Discord"></picture></a><picture><img src="docs/assets/readme/hero/gap-6.png" width="0.937%" align="top"
  alt=""></picture><picture><img src="docs/assets/readme/hero/wechat.png" width="10.416%" align="top"
  alt="WeChat"></picture><picture><img src="docs/assets/readme/hero/row-right.png" width="6.77%" align="top"
  alt=""></picture><picture><img src="docs/assets/readme/hero/bottom.png" width="100%" align="top"
  alt="Join the nanolize community to ask questions, share nano repositories, and discuss ideas. Scan to join Discord or WeChat."></picture>
</p>

## 💡 TLDR: *nanolize* rewrites a repository from scratch into a nano one. Half the tokens, and preserve all (selected) behaviors.

Agents write more of our code every day, and codebases bloat. Bloat is cognitive load. Agents pay for it in tokens, every time they read, edit or run the code. *nanolize* rewrites the code so that every one of those tasks costs less. Install *nanolize* once, name a repository, and the coding agent you already use does the rewrite.

## Quick Start

### Installation

*nanolize* needs Python 3.11 or later, Git, and a coding agent that is logged in. Claude Code runners also need `bwrap` (bubblewrap).

1. Install the runtime, and put the `nanolize` command on the `PATH` your agent starts with:

```bash
git clone https://github.com/NVlabs/nanolize.git
python3 -m venv ~/.local/share/nanolize/venv
~/.local/share/nanolize/venv/bin/pip install ./nanolize
mkdir -p ~/.local/bin
ln -s ~/.local/share/nanolize/venv/bin/nanolize ~/.local/bin/nanolize
nanolize --version
```

2. Add the plugin to your agent. It brings three skills and the *nanolize* MCP server.

```bash
# Claude Code
claude plugin marketplace add https://github.com/NVlabs/nanolize.git
claude plugin install nanolize@nanolize

# Codex
codex plugin marketplace add https://github.com/NVlabs/nanolize.git
codex plugin add nanolize@nanolize
```

Any other agent that speaks MCP can start the server itself with `nanolize serve`.

### *nanolize* your repo in one line

Start a conversation next to the repository and name its folder. The folder must be a Git checkout with nothing uncommitted.

```text
/nanolize:nanolize path/to/repo        # Claude Code
$nanolize path/to/repo                 # Codex
```

The agent opens a local page that shows the run as it goes. You choose the capabilities to keep there and press Submit. To let a run go from start to end with nobody at the keyboard, name the scope and add `unattended=on`:

```text
/nanolize:nanolize path/to/repo scope=all unattended=on
```

A run writes nothing into your checkout and commits nothing on your branch. It works in `nanolize-runs/<repository>/` beside the repository and keeps its own branches. *nanolize* never merges a result branch, and nothing is uploaded unless you ask for it.

When a run is over, `nanolize stop` ends what it left running.

📖 Every option, the run page and setup for other agents such as Antigravity and pi are in the **[documentation](https://nvlabs.github.io/nanolize/doc)**.

## Examples

Repositories that *nanolize* has rewritten, across areas and languages. All 23 nano repositories are published under [`github.com/nanolize`](https://github.com/nanolize), and the [project page](https://nvlabs.github.io/nanolize/) shows several of them running beside their originals.

| Repository | Nano | Area | Language | Tokens | Checks | Scope |
|---|---|---|---|---:|---:|---|
| [facebookresearch/detectron2](https://github.com/facebookresearch/detectron2) | [detectron2-nano](https://github.com/nanolize/detectron2-nano) | Object detection | Python | −36.0% | 222/222 | All |
| [huggingface/accelerate](https://github.com/huggingface/accelerate) | [accelerate-nano](https://github.com/nanolize/accelerate-nano) | Distributed training | Python | −42.5% | 153/153 | All |
| [nerfstudio-project/nerfstudio](https://github.com/nerfstudio-project/nerfstudio) | [nerfstudio-nano](https://github.com/nanolize/nerfstudio-nano) | 3D reconstruction | Python | −48.5% | 28/28 | All |
| [mit-han-lab/llm-awq](https://github.com/mit-han-lab/llm-awq) | [llm-awq-nano](https://github.com/nanolize/llm-awq-nano) | LLM quantization | Python | −50.1% | 35/35 | All |
| [NVlabs/LongLive](https://github.com/NVlabs/LongLive) | [longlive-nano](https://github.com/nanolize/longlive-nano) | Video generation | Python | −72.3% | 36/36 | Selected |
| [deepseek-ai/DeepInfer](https://github.com/deepseek-ai/DeepInfer) | [deepinfer-nano](https://github.com/nanolize/deepinfer-nano) | LLM serving | Python | −19.8% | 47/47 | All |
| [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | [llama.cpp-nano](https://github.com/nanolize/llama.cpp-nano) | LLM inference | C++ | −94.8% | 104/104 | Selected |
| [facebook/react](https://github.com/facebook/react) | [react-nano](https://github.com/nanolize/react-nano) | Web UI | JavaScript | −85.6% | 52/52 | Selected |
| [morluto/rea](https://github.com/morluto/rea) | [rea-nano](https://github.com/nanolize/rea-nano) | Reverse engineering | TypeScript | −99.2% | 8/8 | Selected |
| [lz4/lz4](https://github.com/lz4/lz4) | [lz4-nano](https://github.com/nanolize/lz4-nano) | Compression | C | −60.7% | 31/31 | Selected |
| [seanmonstar/httparse](https://github.com/seanmonstar/httparse) | [httparse-nano](https://github.com/nanolize/httparse-nano) | HTTP parsing | Rust | −45.7% | 22/22 | All |
| [google/uuid](https://github.com/google/uuid) | [uuid-nano](https://github.com/nanolize/uuid-nano) | Identifiers | Go | −62.0% | 53/53 | All |
| [ai/nanoid](https://github.com/ai/nanoid) | [nanoid-nano](https://github.com/nanolize/nanoid-nano) | ID generation | JavaScript | −62.4% | 6/6 | Selected |
| [flightcontrolhq/superjson](https://github.com/flightcontrolhq/superjson) | [superjson-nano](https://github.com/nanolize/superjson-nano) | Serialization | TypeScript | −31.4% | 10/10 | All |
| [antfu/utils](https://github.com/antfu/utils) | [antfu-utils-nano](https://github.com/nanolize/antfu-utils-nano) | Utilities | TypeScript | −47.6% | 18/18 | Selected |
| [psf/requests](https://github.com/psf/requests) | [requests-nano](https://github.com/nanolize/requests-nano) | HTTP client | Python | −40.1% | 101/101 | All |
| [pallets/click](https://github.com/pallets/click) | [click-nano](https://github.com/nanolize/click-nano) | Command-line interfaces | Python | −39.1% | 102/102 | All |
| [pypa/packaging](https://github.com/pypa/packaging) | [packaging-nano](https://github.com/nanolize/packaging-nano) | Python packaging | Python | −47.5% | 123/123 | All |
| [tqdm/tqdm](https://github.com/tqdm/tqdm) | [tqdm-nano](https://github.com/nanolize/tqdm-nano) | Progress bars | Python | −39.5% | 77/77 | All |
| [more-itertools/more-itertools](https://github.com/more-itertools/more-itertools) | [more-itertools-nano](https://github.com/nanolize/more-itertools-nano) | Iterator tools | Python | −59.2% | 10/10 | All |
| [jab/bidict](https://github.com/jab/bidict) | [bidict-nano](https://github.com/nanolize/bidict-nano) | Data structures | Python | −51.7% | 53/53 | All |
| [hukkin/tomli](https://github.com/hukkin/tomli) | [tomli-nano](https://github.com/nanolize/tomli-nano) | TOML parsing | Python | −46.7% | 17/17 | All |
| [theskumar/python-dotenv](https://github.com/theskumar/python-dotenv) | [python-dotenv-nano](https://github.com/nanolize/python-dotenv-nano) | Configuration | Python | −48.2% | 10/10 | All |

**Tokens**: percentage reduction from the original to the nano repository, excluding tests, non-code files, and files kept unchanged. Measured over source and configuration tokens for the nine full-repository Python benchmarks (`detectron2` and `requests` through `python-dotenv`, averaging −45.3%) and source tokens for the 14 additional multi-language repositories (averaging −58.8%). On `Selected` rewrites, the original count includes unselected features. **Checks**: frozen behavior checks passing on the nano repository out of those passing on the original (1,318/1,318 across all 23 repositories; excluding three checks on `DeepInfer` that also fail on the original). **Scope**: what the nano repository keeps of the original. All: every capability. Selected: a subset of the capabilities, chosen for the rewrite.

## How to contribute
- Make sure to have git installed.
- Create your own [fork](https://github.com/NVlabs/nanolize/fork) of the project.
- Clone the repository on your local machine, using git clone and pasting the url of this project.
- Read the `Quick Start` section above, and run the tests before you push: `python -m unittest discover -s tests -v` and `node --test tests/*.test.cjs tests/*.test.mjs`.
- Commit and push your changes.
- Make a pull request when finished modifying the project.

## License
- *nanolize* is released under the Apache 2.0 license.

## Acknowledgement
- [REA](https://github.com/morluto/rea): the plugin structure takes inspiration from REA.
- [codegraph](https://github.com/colbymchenry/codegraph): the structure index of a repository is built by codegraph.
