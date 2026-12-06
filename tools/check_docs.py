#!/usr/bin/env python3
"""Check the documentation pages against the code base they describe (a checkout of nanolize: its README, its manual,
its skills, the documents of its two run pages and its command line). Reads only.
usage: check_docs.py <docsite/content> <nanolize checkout> [<directory with the saved --help of that checkout>]
Without the third argument the help is asked of the checkout itself (python -m nanolize, run from its src)."""
import pathlib, re, subprocess, sys
content, repo = (pathlib.Path(x).resolve() for x in sys.argv[1:3])
helpdir = pathlib.Path(sys.argv[3]).resolve() if len(sys.argv) > 3 else None
docs = {str(p.relative_to(content))[:-3]: p.read_text() for p in sorted(content.rglob('*.md'))}
bad = []
say = lambda ok, what: (print(('ok   ' if ok else 'FAIL ') + what), None if ok else bad.append(what))
sq = lambda s: ' '.join(s.split())

# 0. the name: *nanolize* in a text, nanolize in a fenced block, never with a capital
raw = '\n'.join(docs.values())
say('Nanolize' not in raw and raw.count('*nanolize*') >= 30, f"no page says Nanolize; the name stands as *nanolize* {raw.count('*nanolize*')} times")
text = raw; flat = sq(text); low = flat.lower()
readme = (repo / 'README.md').read_text(); manual = (repo / 'docs' / 'manual.md').read_text()
skill = (repo / 'skills' / 'nanolize' / 'SKILL.md').read_text(); run_skill = (repo / 'skills' / 'nanolize-run' / 'SKILL.md').read_text()
overview, runpage = ((repo / 'docs' / f).read_text() for f in ('run-overview.md', 'run-page.md'))
assets = ' '.join((repo / 'src' / 'nanolize' / 'assets' / f).read_text() for f in ('run-overview.js', 'run-dashboard.js', 'run-overview.html') if (repo / 'src' / 'nanolize' / 'assets' / f).is_file())
everything = ' '.join(sq(s) for s in (readme, manual, skill, run_skill, overview, runpage))

# 1. the options of the table are the options of the skill, with the defaults it gives
head = skill.split('---')[1]; opts = re.findall(r'\[(\w+)=', head)
table = docs['reference/options'].split('## All options')[1].split('## By task')[0]
named = set(re.findall(r'`(\w+)=`', table))
say(set(opts) == named, f'options of the skill = options of the table ({len(named)}; differ: {sorted(set(opts) ^ named)})')
for opt, default in (('unattended', 'off'), ('performance', 'off'), ('parallel', 'off'), ('pair', 'off'), ('public', 'off'), ('scope', 'core'), ('index', 'on'), ('effort', 'high'), ('untested', 'keep')):
    m = re.search(rf'`{opt}=[^`]*` \(default[:]? `?(\w+)`?', skill); row = re.search(rf'\| `{opt}=` \| `(\w+)`', table)
    say(bool(m and row and m.group(1) == default == row.group(1)), f'{opt}= defaults to {default} in the skill and stands first in the table')
say('`untested=keep` (default)' in text and '`untested=drop` (default)' not in text and "| `untested=` | `keep`, `rewrite`, `drop` | `keep` |" in manual, 'untested= defaults to keep on every page')
agents = re.search(r'\[agent=([\w|]+)\]', head).group(1).split('|')
say(sorted(agents) == ['agy', 'claude', 'codex', 'pi'] and all(f'`{a}`' in table for a in agents), f'agent= takes {agents}, and the table names each')
say('--cn' in head and '`--cn`' in table, '--cn is the flag of the skill')
used = set(re.findall(r'(?<![\w-])(\w+)=(?:on|off|all|core|auto|NAME|keep|rewrite|drop|require|<paths>|<path>|claude|codex|agy|pi)\b', text)) - {'command'}
say(used <= set(opts), f'every option a page writes is an option of the skill: {sorted(used - set(opts))}')
say('up to eight authors at once' in sq(skill) and 'up to eight authors' in flat and 'up to four at once' not in flat, 'parallel=on: up to eight authors')
say('at most four author sessions at a time' in sq(skill) and 'up to four authors' in flat, 'without it: four authors of one layer')

# 2. the commands the pages name are commands of the program
def helptext(*cmd):
    if helpdir: f = helpdir / ('help.txt' if not cmd else 'h-' + '-'.join(cmd) + '.txt'); return f.read_text() if f.is_file() else ''
    return subprocess.run([sys.executable, '-m', 'nanolize', *cmd, '--help'], capture_output=True, text=True, cwd=repo / 'src').stdout
out = helptext()
cmds = set(re.findall(r'`nanolize ([a-z][a-z-]+)', text)) | set(re.findall(r'^nanolize ([a-z][a-z-]+)', text, flags=re.M))
known = set(re.search(r'\{([a-z,-]+)\}', out).group(1).split(',')) if out else set()
say(bool(known) and cmds <= known, f'{len(cmds)} commands, all in `nanolize --help`: {sorted(cmds - known)}')
for cmd, flags in (('stop', ['--dry-run', '--all']), ('reset', ['--yes']), ('run-watch', ['--state-root']), ('run-dashboard-restart', ['--state-root', 'run_id']), ('job-resume', ['--state-root', '--allow-execution', 'review_id', 'job_id']),
                   ('job-hold', ['review_id', 'job_id']), ('job-status', ['review_id', 'job_id']), ('job-cancel', ['review_id', 'job_id']), ('count-tokens', ['path']), ('trajectory', ['record', 'site']), ('prompts', ['list', 'show'])):
    say(all(f in helptext(cmd) for f in flags), f'nanolize {cmd} takes {flags}')
say('trajectory record --state-root STATE --output run.json --site run.html --follow' in manual and 'nanolize trajectory record --state-root STATE --output run.json --site run.html --follow' in text, 'the trajectory command is the manual\'s')
for f in sorted(set(re.findall(r'python ((?:scripts|examples)/\w+\.py)', text))): say((repo / f).exists(), f'{f} is in the checkout')
say('getting-started/demos' not in docs and 'demos.md' not in text, 'the page of the offline demos is gone, and nothing links to it')
version = re.search(r'^version = "([^"]+)"', (repo / 'pyproject.toml').read_text(), flags=re.M).group(1)      # the checkout's own version
for cmd in ('git clone https://github.com/NVlabs/nanolize.git', 'python3 -m venv ~/.local/share/nanolize/venv', '~/.local/share/nanolize/venv/bin/pip install ./nanolize', 'ln -s ~/.local/share/nanolize/venv/bin/nanolize ~/.local/bin/nanolize',
            'claude plugin install nanolize@nanolize', 'codex plugin add nanolize@nanolize',      # the two marketplace addresses are the README's (section 4): https, where the manual has the SSH form
            '/nanolize:nanolize ', '$nanolize ', '/skill:nanolize', 'claude plugin marketplace update nanolize', 'claude plugin uninstall nanolize@nanolize', 'claude plugin marketplace remove nanolize', 'claude plugin list',
            'claude mcp list', 'codex plugin list', '/reload-plugins', 'agy plugin validate', 'agy plugin install', 'agy plugin list', 'agy plugin uninstall nanolize', f'nanolize (enabled, {version}) ... 3 skills, 1 MCP server',
            'python -m unittest discover -s tests -v', 'node --test tests/*.test.cjs tests/*.test.mjs'):
    say(cmd in everything and cmd in text, f'as the repository has it: {cmd.strip()}')
say('/nanolize path/to/repo' in text and '`/nanolize tqdm`' in manual, 'Antigravity CLI calls the skill as /nanolize')
say('requires-python = ">=3.11"' in (repo / 'pyproject.toml').read_text() and 'Python 3.11 or later' in text, 'Python 3.11 or later')
pkg = (repo / 'package.json').read_text(); ext = (repo / '.pi' / 'extensions' / 'nanolize.ts').read_text()
say('"pi-package"' in pkg and './.pi/extensions/nanolize.ts' in pkg and (repo / '.pi/extensions/nanolize.ts').is_file() and 'tested with Pi 1.6.0' in ext and 'tested with Pi 1.6.0' in text, 'the Pi package: its extension and the Pi it was tested with')
say((repo / '.antigravity-plugin' / 'plugin.json').is_file() and (repo / 'mcp_config.json').is_file(), 'the Antigravity plugin: its two files are in the checkout')

# 3. names, numbers and limits, as the repository's own documents give them
for lit in ('succeeded', 'completed_with_gaps', 'delivered_with_failures', 'performance_not_preserved', 'performance_not_measured', 'nanolize/input-<id>', '-nanolized-<YYYYmmdd-HHMMSS>',
            'codex/nanolize-<job id>', 'claude/nanolize-<job id>', 'agy/nanolize-<job id>', 'pi/nanolize-<job id>', '~/.cache/nanolize/tools/', '~/.cache/nanolize/runtime/', 'mcp__plugin_nanolize_nanolize__',
            'claude-fable-5-2', 'gemini-4-hydrogen', 'issues.md', 'Submit & start', 'Upload to GitHub', 'Notify me', 'Needs you', 'Core features', 'All features', 'Detailed progress', 'Capability list',
            'Find a capability', 'Suggest ways to choose', 'keep only what inference needs', '3D | 2D', 'carry=awq/kernels/csrc', 'carry=auto,pkg/tables', 'nanolize-runs/',
            'sbatch', 'squeue', 'scancel', 'sinfo', 'bwrap', 'cloudflared'):
    say(lit in everything and lit in text, f'in the repository\'s documents: {lit}')
say('Open the report' in text and 'Open the report' in assets, 'the link to the report is the page\'s own: Open the report')
for word in ('To rewrite', 'Frozen', 'Rewritten', 'Verified', 'Failed', 'Kept'):
    say(f'**{word}**' in overview and re.search(rf'\| [\w ]+ \| {word}\b', docs['guides/run-page']) is not None, f'a capability\'s state, in the page\'s word: {word}')
for said, src in (("limit on behavior repairs (6 by default)", 'Behavior repairs in one job | 6 |'), ('3 rounds in a row without fewer failing tests', 'Repair rounds in a row without fewer failures | 3 |'),
                  ('performance repairs (2 by default', 'up to two performance repairs'), ('`max_benchmarks` timed benchmarks (20)', 'Timed benchmarks in one run | 20 |'), ('`max_claims` (10', 'Claims in one run | 10 |'),
                  ('`tolerance_percent` slower (20)', 'counts as slower only beyond 20%'), ('`repetitions` rounds (5)', 'Rounds in one measurement | 5 |'), ('nobody has viewed it for an hour', 'nobody has viewed it for an hour')):
    say(said in everything and src in flat, f'{said[:60]}')
stages = ['Discover', 'Select scope', 'Freeze contract', 'Rewrite', 'Verify & repair', 'Deliver']
say('Discover, Select scope, Freeze contract, Rewrite, Verify & repair and Deliver' in sq(manual) and all(f'| {n:02d} | {s} |' in docs['concepts/overview'] for n, s in enumerate(stages, 1)), 'the six stages, in the manual\'s order')
linked = sorted(set(re.findall(r'blob/main/(docs/[\w.-]+\.md)', text)))
gone = [d for d in linked if not (repo / d).exists()]
say(not gone, f'{len(linked)} documents of the repository are linked; not in the checkout: {gone}')
pics = sorted(set(re.findall(r'\]\(\.\./assets/([\w.-]+)\)', text)))
say(all((content / 'assets' / p).is_file() for p in pics) and len(pics) >= 5, f'{len(pics)} pictures, all among the assets')

# 4. the words of the README, which the first page and the FAQ repeat, and its table of examples
for cmd in re.findall(r'^(?:claude|codex) plugin \S+ .*$|^git clone .*$|^python3 -m venv .*$|^~/\S+/pip install .*$|^ln -s .*$', readme, flags=re.M):
    say(cmd in docs['getting-started/installation'], f'an installation command of the README: {cmd[:70]}')
for said in ('*nanolize* rewrites a repository from scratch into a nano one. Half the tokens, and preserve all (selected) behaviors.',
             'Agents write more of our code every day, and codebases bloat. Bloat is cognitive load. Agents pay for it in tokens, every time they read, change or run the code. *nanolize* rewrites the code so that every one of those tasks costs less. Install *nanolize* once, name a repository, and the coding agent you already use does the rewrite.',
             '*nanolize* your repo in one line', 'The folder must be a Git checkout with nothing uncommitted.', '*nanolize* is released under the Apache 2.0 license.'):
    say(said in sq(readme) and said in flat, f'as the README has it: {said[:70]}')
home = docs['index']
say('costs less. Install *nanolize* once, name a repository, and the coding agent you already use does the rewrite.\n' in home and 'is a harness' not in home and home.index('## Start here') < home.index('## Why *nanolize*'),
    'the first page: one opening paragraph, then Start here, then Why')
rows = [[x.strip() for x in l.strip('|').split('|')] for l in readme.split('\n') if l.startswith('| [')]
lines = docs['getting-started/examples'].split('\n')
same = lambda r: any(all(part in l for part in (*re.findall(r'\((https://[^)]+)\)', r[0] + r[1]), *(f'| {x} ' for x in r[2:]))) for l in lines)
say(len(rows) == 23 and all(same(r) for r in rows), f'the {len(rows)} rows of the README\'s examples: both addresses, the area, the language and the three figures of each')
for fig in ('−45.3%', '−58.8%', '1,318/1,318'):
    say(fig in readme and fig.lstrip('−').replace('/', ' / ').split(' / ')[0] in text, f'a figure of the README: {fig}')
say('715 / 715' in text and '603 / 603' in text and 715 + 603 == 1318, 'the checks of the two groups add up to the README\'s 1,318')
bib = re.search(r'@techreport\{.*?\n\}', readme, flags=re.S)                  # the README of 1.0 has no citation: then there is nothing to compare
if bib: say(sq(bib.group(0)) in flat, 'the citation is the README\'s')
else: say('@techreport' not in text and '## Citation' not in text, 'no citation on any page, as the README has none')
say('is a harness' not in flat, 'no page says that it is a harness, not a model')
say((repo / 'LICENSE').read_text().lstrip().startswith('Apache License') or 'Apache License' in (repo / 'LICENSE').read_text()[:400], 'the LICENSE of the checkout is Apache 2.0')
say('nvlabs.github.io/nanolize/' in text and 'github.com/NVlabs/nanolize' in text and set(re.findall(r'[\w-]+\.github\.io', text)) == {'nvlabs.github.io'}, 'the project\'s addresses, and no other site of pages')

# 5. nothing the pages must not say
wrong = [w for w in ('pause jobs (resumable)', 'is paused and can be resumed', 'Paused jobs stay resumable', 'Pause running', 'pauses running jobs', 'what it paused', 'resume a paused job') if w in flat]
say(not wrong, f'nothing says that stop pauses jobs {wrong}')
past = [m.group(0) for m in re.finditer(r'(?:[Ss]tages?) (0[0-9])(?:[–-](0[0-9]))?', text) if max(int(n) for n in m.groups() if n) > 6]
say(not past, 'no stage is numbered past the sixth')
say(not re.search(r'(?:^|[\s/<"\'])codegraph(?:\.js)?[>"\']?\s+\S', '\n'.join(re.findall(r'```(?:bash|sh|text)?\n(.*?)```', text, flags=re.S))), 'no command of the indexing tool is shown')
dash = [k for k, v in docs.items() if '—' in v or ' -- ' in v]
say(not dash, f'no dash used as punctuation {dash}')
old = [w for w in ('chat beside the graph', 'Try it without a model', 'private knowledge package', 'Five demos', 'before any nano code exists') if w in flat]
say(not old, f'no wording of the earlier pages that no longer holds {old}')
# 6. what two independent readings of the pages against the code corrected
src = lambda f: (repo / f).read_text()
say('JSON or CSV' not in flat and '"/report/metrics.csv"' not in src('src/nanolize/run_dashboard.py').split('REPORT_ROUTES')[1][:400], 'the report on the run page offers its data as JSON only')
say('is a gap, and the report says so' not in flat and 'By default it stays as the original' in flat and '`keep`, the default' in src('docs/job-tools.md'), 'a leaf without a valid test is kept by default, not reported as a gap')
say('timed out, or was inconclusive' not in flat and 'Runs out of its time limit where the original passed' in flat and 'still counts as failing all of its originally passing' in sq(src('docs/manual.md')), 'a time limit run out where the original passed is a failure, not a gap')
say('an expected result or' not in flat and 'what a failed assertion compared' in flat and 'what the failed assertions of its failing cases compared' in sq(src('docs/manual.md')), 'a repair is told what a failed assertion compared')
say('Capabilities whose checks declare GPUs that this machine lacks are first settled as `untested=` says' in flat and 'settle their capabilities as `untested=` says and submit the pair again' in sq(skill), 'a pair refused for GPUs is settled by untested=, not asked about')
say('ssh -L 8000' not in text and 'ssh -L PORT:127.0.0.1:PORT' in text and 'port=0' in src('src/nanolize/run_dashboard.py'), 'the port of the page is the one in the link')
say('prompt_catalog.py format' in docs['project/contributing'] and 'sync_workflow_docs' not in docs['project/contributing'] and (repo / 'scripts/prompt_catalog.py').is_file(), 'after a prompt edit: prompt_catalog.py format and sync_prompt_docs.py')
say('nanolize/input-' in docs['getting-started/quick-start'] and 'adds branches of its own' in docs['project/faq'], 'the pages say that a run adds its own branches to the repository')
say('tests/nanolize_contracts/' in text and 'tests/nanolize_contracts/' in src('skills/nanolize-run/SKILL.md'), 'the delivered code holds the tests the job designed')
say('this edition' not in flat and 'from publication' not in flat and 'not published' not in flat, 'no word the pages do not explain (edition, publication)')
# 7. where the pages meet the technical report, and what a first reader needed
say('The technical report counts five stages' in flat and 'Select target, Freeze checks, Rewrite, Verify and Deliver' in flat, 'the report\'s five stages are named beside the six of the pages')
say('as the technical report draws them' in flat and "the technical report's whitelist" in flat and 'streaming check freezing' in flat and 'cross-layer authoring' in flat and 'split repair' in flat and 'speculative repair' in flat,
    'the report\'s terms are tied to the pages\' (concurrent freeze and rewrite, whitelist, the names of parallel mode)')
say('a parallel group of authors counting as one' in sq(src('docs/manual.md')) and 'the group counts as one repair' in flat, 'a group of parallel repairs counts as one')
say('There is no token limit by default' in flat and 'which no step of this skill gives a job' in sq(run_skill) and '--add-tokens' not in text, 'a job has no token limit by default')
say('`STATE/reviews/`' in text and '`STATE/jobs/jobs/`' in text and '/ "reviews" / review_id' in src('src/nanolize/execution_server.py') and '/ "runs" / run_id' in src('src/nanolize/run_dashboard.py'), 'where the ids of a run, a review and a job can be read')
say('leaves out the checks that test internal names' in sq(run_skill) and 'Tests that reach into internals are left out' in flat, 'tests of internals are left out, and their public part recovered')
say('Every review of a Python package also gets `installation_checks`' in sq(skill) and 'installs the nano code into a fresh environment' in flat, 'a Python package is also installed fresh')
say('## Replay a run' not in text and 'capability map' not in flat and 'retained check' not in flat, 'one name for one thing (capability graph, frozen check), and no section on replays')
own = pathlib.Path(__file__).with_name('private-words.txt')      # the words of one machine and one cluster; kept beside this script, never sent out with it
private = [w for w in ['SLURM_CONF', 'NANOLIZE_', 'CODEX_HOME', 'CLAUDE_CONFIG_DIR', 'PI_CODING_AGENT_DIR', '/home/', 'localhost:', '/tmp/'] + (own.read_text().split() if own.is_file() else []) if w in text]
say(not private, f'no setting of one cluster, no internal variable, no path of one machine {private}')

print(f'\n{len(docs)} pages, {len(text.split()):,} words\n' + ('ALL OK' if not bad else f'{len(bad)} FAILED'))
sys.exit(1 if bad else 0)
