# Architecture

One Django project. A change lands in the app that already owns that behaviour.

| App | Owns |
| --- | --- |
| `apps.menu` | The menu, the guest page, and Ai Server answers about that menu |
| `apps.tables` | A table, its code, its status, and which guest may place the order |
| `apps.orders` | A placed order, its lines, and whether it is paid |
| `apps.staff` | Sign-in and the order board |
| `apps.ai` | The HTTP client that talks to the model |

`restora/settings.py` reads the environment. `restora/wsgi.py` is the production entry.

Each app keeps its queries and rules in `services/`. A view calls that package, then renders or redirects. It does not query the database and it does not decide the business outcome. A module that defines dataclasses is named `dtos.py`.

Do not add a second web framework, a task queue, or a bundler inside a feature change. A new app needs an ADR in the same change.

The board that can change tables and orders checks that the signed-in staff member is not in the `readonly` group. Looking at the board and changing it are different paths. Keep them that way.
