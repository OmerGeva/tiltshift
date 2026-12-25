# Model authorship

Production records the geometry it verified. A merge, build, preview, tile upload or dry run creates no credits. Both the Release workflow and manual production deploys finish through `scripts/site.mjs deploy`. Keep a full Git checkout and GitHub read access to merged PRs and commits.

## How the history works

The trusted deploy step compares GitHub merge SHAs to first-parent changes in each model folder. The release workflow can wrap a PR merge in another commit. Older imported repositories reused PR numbers, so the script ignores numbers in commit subjects. Direct or imported changes without a matching PR use GitHub's commit author as weaker evidence. Private records retain the source commit and evidence type. PR text and recipe fields cannot set identities.

Each deploy bundles a private inventory with the Worker. The browser never downloads that file. The script checks the public tile release, map code, standalone lot URLs and deployment marker, then sends a random single-deployment credential to the production Worker. The Worker stores only its digest and ignores the request body. A D1 batch appends the deployment, changed versions and author evidence atomically. The unique parent protects against competing releases. Retrying the same request is safe.

The first verified inventory is a reconstructed baseline. Its verification timestamp says when we saw it, never when somebody first published it. Later changes use both decompressed meshes and placement metadata. Moving a model, removing it, or restoring an older version adds a version. Updating only a description, camera, compression or unrelated pages does not. An ID rename counts as a removal and an addition. A deployment with several contributing PRs creates one version per changed model.

If the final check fails, inspect production and repeat the site deploy from the current main branch. No extra model version will appear for an unchanged fingerprint. A deployment outside this workflow, including a dashboard rollback, cannot be reconstructed from Git alone. Use the production command to publish restorations.

## Read a model

`GET /api/models/paris-eiffel-tower/eiffel-tower/history` returns opaque contributors, deployment revisions, PR numbers, event types and nullable agent details. The explorer loads this in the background into `window.map.modelHistory` on selection. The license gallery and standalone building page use `GET /api/models/CITY/ID/authors` for public GitHub usernames. Each links to the earliest associated model PR when available. Direct-commit credits have a name only. Credits without a public GitHub identity are omitted from this display. Anything returned is public. The database keeps raw GitHub IDs, optional Tiltshift user IDs, unclaimed account links and edit reasons private. Future account linking must separately verify control of an identity.

## Owner corrections and agent submissions

Run the command from a trusted checkout with the owner's GitHub login and private `tiltshift-ledger` Wrangler profile. Access to that D1 profile must remain exclusive to the owner. The site and CI do not need the profile. The CLI checks GitHub user ID 1890341, and D1 access controls protect the database itself. As with any Worker binding, a Cloudflare administrator or someone who can replace production code is trusted. Keep production publishing protected.

Before a deployment, supply an optional contributor list for one model and PR. This records an instruction, not a public version. Use opaque user IDs and never use emails. The list replaces the default credit for this PR only. Include the original GitHub identity if that person should also be credited. Each agent field is optional and public.

```sh
node scripts/credit.mjs <<'JSON'
{
  "model": "city/landmark",
  "pr": 123,
  "reason": "Submitted through a shared agent",
  "authors": [
    {"identity": "user:member_42", "provider": "OpenAI", "model": "example", "reasoningLevel": "high"},
    {"identity": "github:123456"}
  ]
}
JSON
```

To correct an entire published version, replace `"pr": 123` with `"version": 1` and supply the full list. The latest version correction takes precedence over PR instructions. Each edit appends an audit entry. Corrections leave the original evidence, deployment date and version number intact.

## Database

Use the Tiltshift account and the D1 database `tiltshift-authorship` bound as `AUTHORSHIP`. Apply `hosting/authorship/schema.sql` with the private profile before the first deployment. The deployment profile needs to publish the Worker with that binding. Keep the ledger separate from the temporary screenshot bucket. No metadata is written to model recipes or tile packs.

Run `node --test tests/authorship.test.mjs` for the offline suite. Local Wrangler checks should use an isolated local D1 database. Never give model builds the owner's administrative credentials.
