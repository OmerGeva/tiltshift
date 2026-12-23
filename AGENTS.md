# Working on Tiltshift

Start from the private repository’s default branch, `main`. Keep the base checkout free for integration. It also holds the built `tiles` folder, which Git ignores and new worktrees copy. Use a separate Git worktree and branch for each assignment. If given an existing checkout, run `git status -sb` and `npm run work -- status` there first. Never switch or clean another contributor’s checkout.

## Pick a scope

- See [parallel development](docs/parallel.md) for the map of responsibilities. Run `npm run work -- list` to see the areas and active local checkouts. Use `npm run work -- owner src/example.ts` to check an individual path.
- Start a task with `npm run work -- start AREA TASK --install`. Use the resulting directory for all work. Omit `--install` if you manage dependencies separately. A task owns its source files and can put focused tests under `tests/AREA/`.
- For one building, vehicle, park or other model, use the [tiltshift-model skill](.agents/skills/tiltshift-model/SKILL.md) and the area `object/CITY/ID`. Keep one `source.json` with every model. Check the publisher’s terms, add each geographic input from the city register, and identify visual references separately. Run `npm run model -- sources` before executing contributed recipes. Two different objects in one city can progress independently.
- Keep generated packs, catalogs, shared dependency manifests and other areas out of a task change. Coordinate any cross-area API or binary format change with its owner. An object contribution does not require a shared registry edit.
- Respect the existing dependency cooldown. Use npm and the lockfile. Check the provenance and publication date of any new dependency. Keep third-party terms explicit and review sources before adding data or assets. The [source ledger](docs/sources.md) distinguishes external services from distributed material.

## Verify and hand off

Run `npm run work -- check` on the task branch. Run `npm test` for SDK changes and the relevant tests from the guide. For models run the skill checks and inspect both themes. Use `npm run preview` for a loopback preview on a free port. Only run trusted model scripts.

Report the branch and commit, what changed, how you verified it, and any unresolved issue. A reviewer can combine committed work in a third checkout. Never push a scratch combination or rewrite the default branch.
