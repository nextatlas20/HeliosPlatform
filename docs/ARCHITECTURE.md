# Architecture Overview

Runtime components live under `platform/`. Cross-cutting helpers shared by
all components live under `shared/`. Build metadata is intentionally minimal
so that individual services can be lifted out without rewriting imports.
