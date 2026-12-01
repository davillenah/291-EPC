# REC-04 · Classification of the seven empty engines (2026-11-29)

Scope: `src/engines/{commissioning,contracts,cost,field,hse,pmo,risk}`. Each holds only a README that says "planned". Nothing was removed, merged or restructured. This is a recommendation for the owner; implementation waits for the owner's decision.

Evidence read: `docs/prsad/PRD.md` (§10 tree lines 152-158, scope line 29, phase table line 80), ADR-0002, ADR-0019, `docs/BACKLOG.md` (no task names any of the seven), `config/pmo/` (pm2, pmi, custom methodologies, project skeleton, workflow), plugin `pm2-docs`, skill `create-management-document`, engines `procurement/{boq,rfq,datasheets}`. No code anywhere imports them (they have no code).

Classes: Core (needed for the product as scoped today), Future (in the PRD for a later phase), Optional (useful, no commitment), Out-of-Scope (not in the PRD scope), Duplicate (the function already lives elsewhere).

| Engine | Class | Evidence | Recommendation |
|---|---|---|---|
| `commissioning` | Future | PRD line 29 and phase 3 list "field and commissioning" as later phases. No backlog task. | Keep the folder. Do not build before an electrical discipline finishes. Candidate to share one `site_execution` design with `field`; decide when phase 3 starts. |
| `field` | Future | Same PRD lines. Overlaps in purpose with `commissioning` (site records, punch lists), not in code. | Keep; same decision as `commissioning`. |
| `cost` | Future, with overlap risk | PRD lists it in the tree only. `procurement/boq` and `rfq` already price material lists, and skill `request-quotation` compares suppliers. | Keep. Before building, define whether `cost` is a pricing layer over the BOQ (recommended) or a separate estimator; avoid a second BOQ. |
| `contracts` | Optional | PRD tree only. Contract documents are issued today through the document catalog and `generate-specification` / `document-writer` (pliegos). | Keep as a placeholder; build only if the owner asks for contract administration. |
| `risk` | Optional | PRD tree only. Risk logs exist as PM² artifacts (`create-management-document`, `config/pmo`). | Keep as a placeholder; first reuse the PM² risk log template. A calculation engine (for example electrical risk scoring) is a separate idea not in any ADR. |
| `hse` | Out-of-Scope (for phases 1-3) | PRD tree only; not in the scope line or the phase table; no ADR or backlog task. | Keep the folder as a reserved name; do not plan work. Revisit when a discipline needs a safety study. |
| `pmo` | Duplicate | The PMO function is already data and skills: `config/pmo` (templates, workflow, methodologies), plugin `pm2-docs`, skill `create-management-document`. ADR-0002 separates "how we build" from "what users do", and the user-side management is covered. | Recommend marking it Duplicate by an ADR and keeping at most a thin binding later; do not create a second PMO implementation. Owner decides whether to remove the folder (a reviewed change, never a silent delete). |

Summary: 0 Core, 3 Future (`commissioning`, `field`, `cost`), 2 Optional (`contracts`, `risk`), 1 Out-of-Scope (`hse`), 1 Duplicate (`pmo`).

Limits of this report: classification comes from documents and the tree, not from usage (the engines have no code). The PRD tree is the only requirement source; if the owner has other plans for `cost` or `hse` they override this table.

## Decisions asked of the owner

1. Confirm or change each class above.
2. For `pmo`: write the Duplicate ADR and keep or remove the folder?
3. For `cost`: pricing layer over `procurement/boq` (recommended) or separate?
4. For `commissioning` and `field`: one shared `site_execution` design, or two engines?
