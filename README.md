# Skill-Gap Reader

Paste in one job ad and see which skills it asks for, and which of them I have, partly have or still need.

**Status:** in progress. The spec, skill lists and tests are done. The first version of the reader is next.

## Why I'm building it

Job ads mix real requirements with boilerplate, so it's hard to tell which applications are worth the effort. I decoded three South African ads by hand first, to define what a correct answer looks like.

## What's here

- `worked-examples.md`: the three ads, decoded by hand
- `skills_to_scan.json`: the skills to look for, and the words that signal each one
- `my_skills.json`: my own level for each skill
- `test_reader.py`: what the first version must do

## What the levels mean

- **have**: I could use it on day one of a job
- **partial**: I've used or studied it, but would need a refresher
- **gap**: I don't have it yet

## Limits of the first version

It will match keywords, so it won't be able to tell a requirement from a duty, or spot ads that filter on marks and degree instead of skills.
