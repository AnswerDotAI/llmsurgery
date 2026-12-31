# Release notes

<!-- do not remove -->

## 0.0.31

### New Features

- Rebuild compaction from original records via CompactDoc, add --brief mode across hosts, and replace fork_curated with fork_compact ([#57](https://github.com/AnswerDotAI/llmsurgery/issues/57))


## 0.0.30

### New Features

- Include retained Claude Code history across compactions ([#56](https://github.com/AnswerDotAI/llmsurgery/pull/56)), thanks to [@jph00](https://github.com/jph00)


## 0.0.29

### Bug Fixes

- Keep instructions in order when skipping prompts in Claude and Codex dialogs ([#55](https://github.com/AnswerDotAI/llmsurgery/pull/55)), thanks to [@jph00](https://github.com/jph00)


## 0.0.28

- Py 3.14 compat


## 0.0.27

### New Features

- Preserve queued Claude messages and agent reports during compaction ([#54](https://github.com/AnswerDotAI/llmsurgery/pull/54)), thanks to [@jph00](https://github.com/jph00)


## 0.0.26

### Bug Fixes

- Recognize Codex tool calls with empty arguments and align Antigravity checkpoint timestamps ([#53](https://github.com/AnswerDotAI/llmsurgery/pull/53)), thanks to [@jph00](https://github.com/jph00)


## 0.0.25

### New Features

- Skip child threads in `project_thread` so it returns the newest top-level thread ([#52](https://github.com/AnswerDotAI/llmsurgery/issues/52))


## 0.0.24

### New Features

- Pass policy dicts to compact APIs, make Codex compaction incremental, share raw-cell dialog helpers, and move mtime check to `mirror_sess` ([#51](https://github.com/AnswerDotAI/llmsurgery/issues/51))


## 0.0.23

### New Features

- Support zstd Codex rollouts, resolve mirror `history_base` links, preserve `multi_agent_version` on compaction, and handle agent context items ([#50](https://github.com/AnswerDotAI/llmsurgery/issues/50))


## 0.0.22

### New Features

- Improve session compaction and archive complete conversations ([#49](https://github.com/AnswerDotAI/llmsurgery/pull/49)), thanks to [@jph00](https://github.com/jph00)


## 0.0.21

### New Features

- Preserve SKILL.md reads verbatim, emit historical system messages on Antigravity compaction, and migrate to fastship ([#48](https://github.com/AnswerDotAI/llmsurgery/pull/48)), thanks to [@jph00](https://github.com/jph00)
- Skip child convs in agy `project_conv`/`prompt_hist`, ignore empty WAL files, open closed DBs immutable, and allow db paths in `conv_file` ([#47](https://github.com/AnswerDotAI/llmsurgery/issues/47))

### Bug Fixes

- Resolve dialog path in `set_dlg` so registration survives cwd changes ([#15](https://github.com/AnswerDotAI/llmsurgery/pull/15)), thanks to [@RensDimmendaal](https://github.com/RensDimmendaal)


## 0.0.20

### New Features

- Add Antigravity conversation support with agy module, agycompact CLI, and sess, mirror, and compact integration ([#46](https://github.com/AnswerDotAI/llmsurgery/issues/46))
- Return FullString from doc() so complete documentation is retained during compaction ([#45](https://github.com/AnswerDotAI/llmsurgery/issues/45))


## 0.0.19

### New Features

- Compaction follows paginated rollouts, folds agent reports into the document, keeps full results untruncated, and resolves rollouts by session id ([#44](https://github.com/AnswerDotAI/llmsurgery/issues/44))
- Compact agent reports and task notifications with a 2x assistant budget, drop stop-hook feedback, and keep agent envelopes out of `last_n` ([#43](https://github.com/AnswerDotAI/llmsurgery/issues/43))


## 0.0.18

### New Features

- Move dialog/chat conversion imports from aidialog to new aihist package ([#42](https://github.com/AnswerDotAI/llmsurgery/issues/42))

### Bugs Squashed

- Handle user records that mix tool results with new user text, and anchor fork transcripts that begin with a tool result ([#41](https://github.com/AnswerDotAI/llmsurgery/issues/41))


## 0.0.17

### New Features

- Add claudecompact and codexcompact ([#40](https://github.com/AnswerDotAI/llmsurgery/issues/40))
- Preserve rollout ordinals on synthetic Codex compactions; drop `prepare_compaction` strip arg; restructure skill.py guidance ([#39](https://github.com/AnswerDotAI/llmsurgery/issues/39))
- Rewrite compact, oai, and sess prose docs for clarity and accuracy ([#38](https://github.com/AnswerDotAI/llmsurgery/issues/38))


## 0.0.16

### New Features

- Render the renamed clikernel py tool as fenced code in compact transcripts ([#37](https://github.com/AnswerDotAI/llmsurgery/pull/37)), thanks to [@jph00](https://github.com/jph00)


## 0.0.15

### New Features

- Rename `fork_sess` to `fork_curated`, run locked agents via fastclaude astream, and drop the deferred-tool MCP query layer ([#36](https://github.com/AnswerDotAI/llmsurgery/issues/36))


## 0.0.14

### New Features

- Move Claude Code session read/write primitives out of llmsurgery.ant into fastclaude.session ([#34](https://github.com/AnswerDotAI/llmsurgery/issues/34))
- Add shared MAXLEN constant (180) in utils and use it as the default preview length in `sess_search` and `item_search` ([#33](https://github.com/AnswerDotAI/llmsurgery/issues/33))
- gpt: convert ChatGPT web conversations to dialogs ([#32](https://github.com/AnswerDotAI/llmsurgery/pull/32)), thanks to [@kafkasl](https://github.com/kafkasl)
- Raise FileNotFoundError in `resolve_session` when no transcripts exist for the project ([#31](https://github.com/AnswerDotAI/llmsurgery/issues/31))


## 0.0.13

### New Features

- ant: chain around uuid-less bookkeeping records; oai: add optional strip callable to `prepare_compaction`/`compact_session` ([#30](https://github.com/AnswerDotAI/llmsurgery/issues/30))
- Add `recent_sess` and sess2nb -r to convert the newest session for the current directory; sess2nb Out now appends .ipynb if missing ([#29](https://github.com/AnswerDotAI/llmsurgery/issues/29))


## 0.0.12

### New Features

- Emit plain prompt content in dlg2msgs/dlg2items, add toolUseResult and entrypoint fields to `mk_rec` ([#28](https://github.com/AnswerDotAI/llmsurgery/issues/28))


## 0.0.11

### New Features

- Make `openai_codex` and json5 imports optional in oai module so it degrades gracefully when those packages are not installed ([#27](https://github.com/AnswerDotAI/llmsurgery/issues/27))


## 0.0.10

### New Features

- Add session mirror module for ipynb transcript indexing, plus per-message provenance meta and dedup/fallback record handling ([#26](https://github.com/AnswerDotAI/llmsurgery/issues/26))
- Migrate to aidialog typed message parts (Text/Thinking/ToolUse/ToolResult) replacing Part/PartType ([#25](https://github.com/AnswerDotAI/llmsurgery/issues/25))
- Add llmsurgery.sess: cross-host session lookup by id prefix and dialog reading, with sess2nb CLI ([#24](https://github.com/AnswerDotAI/llmsurgery/issues/24))
- Guard session chains against uuid cycles/duplicates, accept bare `mcp__` tool names in dialogs, and drop dlg2thread ([#23](https://github.com/AnswerDotAI/llmsurgery/issues/23))


## 0.0.9

### New Features

- Add dlg2compact flat-document projection and table-driven `call_renderers` dispatch ([#22](https://github.com/AnswerDotAI/llmsurgery/issues/22))
- Move hist module from llmsurgery to aidialog ([#21](https://github.com/AnswerDotAI/llmsurgery/issues/21))
- Point session-reading docs at dialogs first, and make search hits `L`-based with sized truncation previews ([#20](https://github.com/AnswerDotAI/llmsurgery/issues/20))

### Bugs Squashed

- Fix CI: add tiktoken to required dependencies ([#14](https://github.com/AnswerDotAI/llmsurgery/pull/14)), thanks to [@ncoop57](https://github.com/ncoop57)
- add missing deps ([#11](https://github.com/AnswerDotAI/llmsurgery/pull/11)), thanks to [@RensDimmendaal](https://github.com/RensDimmendaal)


## 0.0.8

### New Features

- Use the message model from aidialog rather than fastllm ([#19](https://github.com/AnswerDotAI/llmsurgery/pull/19)), thanks to [@jph00](https://github.com/jph00)
- Refactor tool-call wire format: replace details-block parsing with `strip_tools`, simplify JSON tool schema ([#18](https://github.com/AnswerDotAI/llmsurgery/issues/18))


## 0.0.7

### New Features

- Move hist and compact modules into llmsurgery, replace antskill with unified skill entry point, and add Codex `web_search_call` support ([#17](https://github.com/AnswerDotAI/llmsurgery/issues/17))


## 0.0.6

### New Features

- Migrate to aidialog ([#16](https://github.com/AnswerDotAI/llmsurgery/issues/16))
- Add tool deferral, deferred-session resume, and stream-event query support to ant module ([#13](https://github.com/AnswerDotAI/llmsurgery/issues/13))
- Add `incl_out`/`trunc_out` to message views and normalize `parse_exec` MCP tail matching across Codex versions ([#12](https://github.com/AnswerDotAI/llmsurgery/issues/12))
- Replace hand-rolled Codex app-server client with `openai_codex` SDK, add synthetic thread compaction, normalize LaTeX in AI rendering, and make Dialog iterable ([#10](https://github.com/AnswerDotAI/llmsurgery/issues/10))


## 0.0.5

### New Features

- Split dlgskill into transactional file functions and in-memory session methods; reorder Dialog(name=) keyword, add MsgRow snapshots, rename hist `to_xml`→`hist_xml` and `exhash_msg`→`msg_exhash`, replace `python_msgs`/`ast_msgs` with `msg_ast_replace` ([#8](https://github.com/AnswerDotAI/llmsurgery/issues/8))


## 0.0.4

### New Features

- Expand Codex session support (read/write/build rollouts, custom tools, thread↔dialog round-trip), add locked headless subagent runner, and support dotted tool names + lnhash view in dialog editing ([#7](https://github.com/AnswerDotAI/llmsurgery/issues/7))
- Add compact DSL and synthetic session compaction; replace synthetic ant fixtures with real Claude Code transcripts; add structural search predicates, session naming/resolution, and Dialog↔Message backrefs ([#6](https://github.com/AnswerDotAI/llmsurgery/issues/6))
- Add `reads_ipynb` for reading dialogs from JSON strings ([#3](https://github.com/AnswerDotAI/llmsurgery/pull/3)), thanks to [@jackhogan](https://github.com/jackhogan)


## 0.0.3

### New Features

- `split_msg`: drop `parts` param and absorb one `\n\n` at each cut for byte-exact merge round-trip ([#5](https://github.com/AnswerDotAI/llmsurgery/issues/5))


## 0.0.2

### New Features

- Rename dlg2canon→dlg2chat and msgs2hist→dlg2hist, add sections/headers, kernel output streaming, exported-code property, expanduser paths, and session system-record round-tripping ([#4](https://github.com/AnswerDotAI/llmsurgery/issues/4))


## 0.0.1

### New Features

- Add `append_sess` to chain records onto an existing session tail; misc style cleanups ([#1](https://github.com/AnswerDotAI/llmsurgery/issues/1))
