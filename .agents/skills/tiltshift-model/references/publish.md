# Publish a model

## Prepare the review

Inspect the views. Commit only the object folder for a city pack, or the model folder and its own city and source JSON files for a [standalone lot](lot.md). Replace this example with what you changed and observed. The latest non-merge commit touching the featured model supplies the summary and optional review notes. Include only checks you performed. Put the evidence and known estimates in `source.json`.

```sh
npm run work -- check                        # add object/CITY/ID if the branch has another name
git add cities/CITY/landmarks/ID
git commit -m "Refine the clock tower roof and light the four clock faces" \
  -m "Visual-review: All four faces are visible on orbit. The surrounding windows stay dark.
Overhead: The north setback matches the aerial photograph. Chimney height is estimated."
npm run model -- pr --dry-run
```

Read `.cache/model-pr.md`. The dry run checks the sources and compiles the changed models against your local `origin/main`. It reuses the inspected pair when the meshes, camera, tile release and images match. Missing or stale images trigger a fresh render. Inspect any new views before publishing.

## Open or refresh a PR

```sh
npm run model -- pr
```

This pushes the committed branch and opens or updates a PR against `main`. It uses your origin for the model and the separate `previews` branch. For a fork, the PR targets the parent. Two compact copies of the inspected frames link to a specific preview commit so they survive branch deletion. The original PNGs stay local. The first model in city and ID order supplies the pair for a batch. The table links to individual source records and shows up to 100 models. A shared mesh is counted once.

The command requires GitHub CLI access and Git push access. In a sandbox with an HTTPS origin and `GH_TOKEN`, use `gh auth setup-git` if Git needs a credential helper. No Cloudflare credentials are needed. To keep a note through future updates, put it below `<!-- end tiltshift model review -->`. An existing free-form description is kept below the new review.

## Release from a checkout

```sh
npm run release
```

`npm run release` finds every model on the branch that is not live and takes it live. A contributed recipe is code, so read it before you run this.

1. Brings the branch up to date with `main` and refuses anything besides model folders and lot projects in `examples/`.
2. Compiles only the new or changed models.
3. Uploads the changed files while it makes the portraits and license record. A lot gets its own address and an entry in `site/ui/lots.json` instead. Nobody sees an upload until `main` names it.
4. Pushes the branch, opens or refreshes the screenshot-first PR, verifies the description and head, then merges it. A separate PR command is optional.
5. Deploys tiltshiftmaps.com, then waits until the live site shows the release. The deploy includes anything else already on `main`.

Afterwards open the printed link and look at the model in day and night. Report the link and the pull request.

To try everything without publishing, use `npm run release -- --dry-run` in a scratch clone, since it also changes the shared files.

## From GitHub

The [Release workflow](https://github.com/tiltshift-maps/tiltshift/actions/workflows/release.yml) does the same for one pull request, including one from a fork. No keys or checkout are needed. It takes longer, since GitHub builds the models again.

1. Read the recipes in the pull request.
2. Tick **Release to tiltshiftmaps.com** in the comment on the pull request. It takes write access and builds only the commit it names. A push clears the box. The first job builds without any key.
3. Follow the link in the comment when it says **Ready to go live**. Inspect `day.jpg`, `night.jpg` and the portraits in the release artifact. Approve the second job to publish both screenshots, refresh the same PR, merge, deploy and check the live site.

The comment appears on pull requests that hold nothing but models, except drafts. Run the **Release checkbox** workflow to add it where it is missing, or start the Release workflow with a pull request number.

Only the reviewers of the `release` environment can approve. The second job never runs a recipe. It accepts only the files these models can have and refuses the build if the pull request or the models on `main` changed. Then start a new run. Approve soon after the build, since a model that lands on `main` in the meantime can stop the release. If only the deploy failed, use **Re-run failed jobs**.

## If it stops

Fix the cause and run it again. Repeating it is safe.

- The PR and preview images become public before the merge. A failed PR update stops the merge. Fix GitHub access and retry.
- **The merge is refused**: someone else published first. Running it again starts from their release.
- **`git merge` fails**: the branch conflicts with `main`, often because the same model landed there first. Compare the two and ask which to keep. Trying again does not help until the branch is updated.
- **The deploy fails after the merge**: the model is on `main` but the site is old. Run `npm run site -- deploy` from a clean, current `main`.

Everyone using the code gets the model with `npm run tiles`. An app can also read the release directly, and stays on it until the address changes.

```js
createMap({ container: 'map', place: 'ID', tiles: 'https://tiles.tiltshiftmaps.com/p/RELEASE/' })
```

## How a release works

Built tiles are in the `tiltshift-tiles` bucket at `https://tiles.tiltshiftmaps.com/p/ID/`, not in Git. A release never changes after it is published. A new one holds only the files that changed and a small set that every map opens first. Its `city.json` says which older release has each of the others. Old releases must stay, because newer ones read from them. Never delete or overwrite anything under `p/`. The same goes for `k/`, which has a smaller copy of every tile for browsers with the WebAssembly decoder. `npm run release` makes those by itself.

## The keys

**In a sandbox**, one Cloudflare token covers both the upload and the deploy. Set it as `CLOUDFLARE_API_TOKEN`. It is an account API token for the tiltshift account with these permissions:

| Permission | For |
|---|---|
| Workers R2 Storage Bucket Item Write, on `tiltshift-tiles` only | Uploading tiles |
| Workers Scripts Write, Account Settings Read | Deploying the site |
| Workers Routes Write, on tiltshiftmaps.com | Deploying the site |

**On GitHub**, the workflow uses the secrets `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY` and `CLOUDFLARE_API_TOKEN`.

**On a maintainer's computer**, the AWS profile `tiltshift-r2` and the Wrangler profile `tiltshift` are used instead.

Recipes run without these keys in their environment. Never ask for a key in chat, print one or write one to a file.

## Undo

Removing a model is by hand. Revert the model's pull request, merge that, and run `npm run site -- deploy`. The old release is still in storage.
