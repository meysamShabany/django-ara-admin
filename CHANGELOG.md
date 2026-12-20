# Changelog

## [1.1.0] - 2026-12-21

Every page of the admin is now themed.

- Dashboard: app groups as cards with a turquoise header and a gold shamseh, quick "Add" and "Change" buttons, and a recent actions card; in light, dark and right-to-left pages and on phones.
- README: new screenshots of the dashboard, dark mode and the phone layout.

## [1.0.1] - 2026-12-20

- Fix: on change and add forms, the help text under a single field was squeezed into a narrow column, one word per line
  (for example the username and password help on the "Add user" page). It now sits under the field at full width, in
  left-to-right and right-to-left pages.

## [1.0.0] - 2026-12-20

First stable release. Every part of the admin is themed except the index (dashboard) page.

- Header: site name with a shamseh, user avatar, theme switch, girih pattern and tile band; a menu button on small screens.
- Sidebar: app groups, the current page marked with a shamseh, quick "Add" links and the filter field.
- Forms: fieldsets, fields, inlines and the submit row.
- Login page: a lapis arch with a gold edge on a girih background.
- Font: Vazirmatn (variable font) for Persian and Latin text.
- Change lists on phones: full-width search and actions, and a table that scrolls inside its card.
- Form widgets: autocomplete fields, the stacked two-column selector and the selected calendar day now follow the theme in light and dark mode.
- README with screenshots, and a contributing guide.

## [0.1.2] - 2026-12-18

- Fix: the title of the chosen column in the two-column selector was white on a light background and could not be read.

## [0.1.1] - 2026-12-18

- Form widgets: date and time pickers, the buttons next to related fields, and the two-column selector, in light and dark mode.
- Footer: a Persian city skyline with Persepolis (Takht-e Jamshid) at its centre, at the bottom of every admin page, an arch panel under the open sidebar, and a turquoise band with a gold medallion. It follows light and dark mode and right-to-left pages, and is hidden on the login page and in popups.

Not styled yet: fonts, header, sidebar, dashboard, forms and the login page.

## [0.1.0] - 2026-12-17

First release.

- Light and dark colour tokens: turquoise and lapis palette for every admin page, in light, dark and automatic modes.
- Change list: toolbar, search, bulk actions, results table, filters, date hierarchy and pagination.
- Persian geometric images: shamseh, girih and tile.
- Example project with a demo app and fixture data.

Not styled yet: fonts, header, sidebar, dashboard, forms, form widgets and the login page.

## [0.1.0a1] - 2026-12-16

First pre-release, for testing. Install it with `pip install --pre django-ara-admin`.

- Example project with a demo app (books, authors, publishers, reviews) and fixture data.
- Dark mode colour values.
- Change list styling: toolbar, search, bulk actions and results table.
- Persian geometric images: shamseh, girih and tile.

The light colour tokens, fonts, header, sidebar, dashboard, forms and login page are not styled yet.

## [0.0.1] - 2026-12-14

- Project skeleton.
