# Publish a model

```sh
npm run work -- check                        # add object/CITY/ID if the branch has another name
git add cities/CITY/landmarks/ID
git commit -m "Add NAME"
npm run release
```

`npm run release` finds every model on the branch that is not live and takes it live. A contributed recipe is code, so read it before you run this.

1. Brings the branch up to date with `main` and refuses anything besides model folders.
2. Compiles only the new or changed models.
3. Uploads the changed files while it makes the portraits and license record. Nobody sees an upload until `main` names it.
4. Pushes, opens a pull request if there is none, and merges it.
5. Deploys tiltshiftmaps.com, then waits until the live site shows the release. The deploy includes anything else already on `main`.

Afterwards open the printed link and look at the model in day and night. Report the link and the pull request.

To try everything without publishing, use `npm run release -- --dry-run` in a scratch clone, since it also changes the shared files.

## From GitHub

The [Release workflow](https://github.com/tiltshift-maps/tiltshift/actions/workflows/release.yml) does the same for one pull request, including one from a fork. No keys or checkout are needed. It takes longer, since GitHub builds the models again.

1. Read the recipes in the pull request.
2. Choose **Run workflow** and enter the number of the pull request. The first job builds without any key.
3. When it is done, look at the portraits in the `release` file on the run page. Then approve the second job, which uploads, merges, deploys and checks the live site.

Only the reviewers of the `release` environment can approve. The second job never runs a recipe. It accepts only the files these models can have and refuses the build if the pull request or the models on `main` changed. Then start a new run. If only the deploy failed, use **Re-run failed jobs**.

## If it stops

Fix the cause and run it again. Repeating it is safe.

- **Before "Merging"**, nothing is public.
- **The merge is refused**: someone else published first. Running it again starts from their release.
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
