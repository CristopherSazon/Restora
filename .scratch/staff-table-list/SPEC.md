# Staff table list

Status: ready-for-agent

Category: enhancement

## Problem Statement

Staff can sign in and watch placed orders on a board, and each order names its table. Staff cannot see the room. A table that is ready, occupied, ready for payment, or paid does not appear unless it has an order card, and the card shows the order's status rather than the table's. Staff cannot tell, at a glance, which tables are free and which still say order placed after the order has moved on.

## Solution

On the order board, under a Tables heading and above the order columns, staff see every saved table in number order. Each table shows its number and its status: Table ready, Occupied, Order placed, Ready for payment, or Paid. Each status looks different, and the words stay readable. Selecting a table does nothing. Staff cannot change a table from this list. The list reloads with the board. Dragging an order still does not change the table.

## User Stories

1. As staff, I want to see the tables on the order board, so that I can watch the room while I watch the orders.
2. As staff, I want a Tables heading on that list, so that I can tell the tables from the orders.
3. As staff, I want the tables above the order columns, so that I see the room before I look at the tickets.
4. As staff, I want every saved table in the list, so that a quiet table is still visible.
5. As staff, I want a table that is table ready included, so that an empty room still shows its seats.
6. As staff, I want the tables in number order, so that I can find a table without hunting.
7. As staff, I want each table to show its number, so that I know which seat I am looking at.
8. As staff, I want each table to show its status, so that I know whether it is ready, occupied, order placed, ready for payment, or paid.
9. As staff, I want a ready table to say Table ready, so that the list uses the cafe's words.
10. As staff, I want an occupied table to say Occupied, so that a seated table is not described as ready.
11. As staff, I want a table with a placed order to say Order placed, so that I can see which tables have ordered.
12. As staff, I want a table that is ready for payment to say Ready for payment, so that I can see who is waiting to pay.
13. As staff, I want a paid table to say Paid, so that I can see which tables are finished.
14. As staff, I want each status to look different from the others, so that I can scan the room without reading every label.
15. As staff, I want those status words to stay visible, so that the look is not the only way to tell the statuses apart.
16. As staff, I want selecting a table to do nothing, so that watching the room does not open an order or leave the board.
17. As staff, I want no control that changes a table's status, so that monitoring cannot mark a table paid, ready, or occupied.
18. As staff, I want the list to leave out an order number, so that a table shows the table's status and not the order.
19. As staff, I want the list to leave out the order's status, so that Preparing on a card is not repeated as if it were the table.
20. As staff, I want a table that says Order placed to keep saying Order placed after I move its order to preparing, so that dragging a ticket does not pretend the table changed.
21. As staff, I want the same table to keep its status when I move its order to ready, completed, or cancelled, so that the order board and the table list stay separate.
22. As staff, I want the list to refresh when the board refreshes, so that a newly placed order shows its table as Order placed without a separate action.
23. As staff, I want that refresh about every 10 seconds, so that the tables stay in step with the orders.
24. As staff, I want the tables to wrap into a grid on a phone, so that I can see them without a second sideways scroll.
25. As staff, I want a missing table number left out, so that the list shows only tables that exist.
26. As staff, I want the twelve seeded tables when none have been removed, so that the room I know is the room I see.
27. As staff, I want an occupied table with no placed order to say Occupied, so that status comes from the table and not from the presence of a card.
28. As staff, I want a table that is ready for payment to say Ready for payment even when its order is no longer open, so that the list does not invent a different status.
29. As staff, I want the order columns to remain on the board, so that I can still move orders while I watch the tables.
30. As staff, I want Menu and Sign out to remain, so that the list does not replace the rest of the board.
31. As a guest, I want the table list to stay off the home page, so that the menu is still the guest's page.
32. As a person who is not signed in as staff, I want the board to send me to sign in, so that the table list stays with staff.
33. As staff, I want a signed-in staff member who is already on the board to see the list without a second sign-in, so that monitoring is part of the board they already use.

## Implementation Decisions

- Two modules. The table list reads every saved table in number order and exposes each table's number and status label. It does not create, delete, or update a table. The staff board renders that list.
- The staff board is the existing signed-in page. It gains a Tables heading and the list above the order columns. The order columns, the way an order moves, Menu, and Sign out stay as they are.
- The list is a wrapping grid. On a narrow screen the tiles wrap. They do not form a second horizontally scrolling row.
- Each status has a distinct look. The label remains readable. The exact colors are not fixed, as long as the five statuses can be told apart and the words can still be read.
- The status labels are Table ready, Occupied, Order placed, Ready for payment, and Paid. The guest sentence that lowercases a status is unchanged.
- A table entry is not a link, not a button, and not a form. Selecting it does not navigate, does not scroll to an order, and does not submit.
- The board keeps its existing reload of about every 10 seconds. The table list updates because it is part of that page. There is no separate refresh for tables.
- There is no new address, no new account, and no schema change. Tables already have one status each, and the seeded tables are numbered 1 through 12.
- Moving an order still updates only that order. The table list keeps showing the table's own status afterward.
- A number that has no saved table is omitted. The list does not invent an unknown seat for a gap in the numbers.

## Testing Decisions

- A good test checks behavior from the outside. It signs in, requests the staff board, and asserts what the page shows. It does not assert private helpers, stylesheet class names, or the exact color of a status.
- The staff board page is tested. Prior art is the existing staff board tests, which sign in as staff and request the board.
- The page shows a Tables heading above the orders. With the seeded tables unchanged, it shows tables 1 through 12 in that order, each with Table ready.
- When tables have been set to occupied, order placed, ready for payment, and paid, the page shows those labels on the matching table numbers, still in number order.
- A table number that was removed is absent. The remaining tables stay in number order.
- The page does not offer a control that changes a table's status, and it does not show an order number or an order status inside the table list.
- After staff move an order to another column, the table's status on the page is unchanged.
- A person who is not staff is still sent to sign in and does not receive the table list.
- The guest home page is not asserted for this list.
- The table list is not given its own test suite. What the board page shows is the test of that read.

## Out of Scope

- Changing a table's status from the list, or any new way for staff to mark a table ready, occupied, ready for payment, or paid.
- Showing an order number or an order status on a table.
- Opening a guest order page, or scrolling to an order, from a table.
- Updating a table when an order moves between received, preparing, ready, completed, and cancelled.
- A payment flow. Ready for payment and paid are shown when a table already has that status.
- A separate tables page, or the table list on the guest home page.
- Always drawing seats 1 through 12 when a saved table is missing.
- Staff placing an order. That remains forbidden and is not part of this list.
- Choosing a final palette beyond a distinct, readable look for each status.
- New table statuses.

## Further Notes

- The domain words are Guest, Menu item, Category, Order, Table, and Staff, as in the glossary at the project root. Staff see every table on the order board, by number and status only. Selecting a table does nothing, and staff cannot change that status. Staff also cannot place an order.
- A table can say Order placed while its order says Preparing, Ready, Completed, or Cancelled. The list shows the table.
- No architecture decision record. A read-only list on the existing board is easy to replace later with a way to change a table.
- The specific color of each status is still open. The labels are not.

## Comments

> *This was generated by AI during triage.*

## Agent Brief

**Category:** enhancement
**Summary:** Show every saved table and its status on the staff order board, read-only.

**Current behavior:**
A signed-in staff member sees placed orders in five columns and can move an order between those columns. Each order names its table. The board does not list tables. A table that is table ready, occupied, ready for payment, or paid is invisible unless it has an order card, and the card shows the order's status rather than the table's. The board reloads about every 10 seconds. A person who is not staff is sent to sign in. Moving an order does not change the table. Staff cannot place an order.

**Desired behavior:**
On that same board, under a heading Tables and above the order columns, staff see every saved table in number order. Each entry shows the table number and one status label: Table ready, Occupied, Order placed, Ready for payment, or Paid. Each status looks different, and the label stays readable. The tiles wrap into a grid, including on a phone. Selecting a table does nothing: it is not a link, a button, or a form. The list shows no order number and no order status. A missing table number is omitted. The twelve seeded tables appear when none have been removed. The list updates when the board reloads. Moving an order to preparing, ready, completed, or cancelled leaves the table status unchanged, so a table can still say Order placed while its order says something else. Menu, Sign out, and the order columns stay. The guest home page does not gain this list.

**Key interfaces:**
- The staff order board for a signed-in staff member — gains the table list above the order columns. The existing order columns and the action that moves an order stay.
- A table's number and its single status — the list reads saved tables in number order and shows the status labels above. It does not create, delete, or update a table.
- The board's existing reload of about every 10 seconds — the table list updates with that reload. No separate table refresh.
- Sign-in for the board — a person who is not staff still does not receive the list.

**Acceptance criteria:**
- [ ] A signed-in staff member sees a Tables heading above the order columns.
- [ ] With the seeded tables unchanged, the page shows tables 1 through 12 in that order, each labeled Table ready.
- [ ] When tables are occupied, order placed, ready for payment, and paid, the page shows those labels on the matching numbers, still in number order.
- [ ] A removed table number is absent. The remaining tables stay in number order.
- [ ] The table list does not show an order number or an order status, and it offers no control that changes a table.
- [ ] Selecting a table does not navigate, scroll to an order, or submit.
- [ ] After an order moves to another column, that table's status on the page is unchanged.
- [ ] The five statuses can be told apart visually, and each label remains readable.
- [ ] The tiles wrap on a narrow screen instead of forming a second horizontal row.
- [ ] A person who is not staff is sent to sign in and does not receive the table list.
- [ ] The guest home page does not show the table list.
- [ ] Menu, Sign out, and the order columns still work as they do now.

**Out of scope:**
- Changing a table's status from the list, or any new way to mark a table ready, occupied, ready for payment, or paid.
- Opening a guest order page, or scrolling to an order, from a table.
- Updating a table when an order moves.
- A payment flow. Ready for payment and Paid are shown only when the table already has that status.
- A separate tables page.
- Always drawing seats 1 through 12 when a saved table is missing.
- Letting staff place an order.
- Choosing a final palette beyond a distinct, readable look for each status.
- New table statuses.
