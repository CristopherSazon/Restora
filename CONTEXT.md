# Restora

Restora is a cafe menu a guest browses on the home page. This context covers that menu and the guest's current order. A table session is not part of this slice.

## Language

**Guest**:
A person browsing the menu and building an order, with no account.
_Avoid_: User, customer, diner

**Menu item**:
A food or drink a guest can add to an order. It has a name, description, a price in US dollars, a photo, one category, a display order, and an optional badge such as BESTSELLER.
_Avoid_: Product, dish, SKU

**Category**:
A grouping of menu items used to filter the menu. The set is Breakfast, Lunch, Coffee, Drinks, and Pastries. A category may contain no items.
_Avoid_: Tag, collection, section

**Order**:
The menu items a guest has selected during this visit to the home page. Each menu item appears on at most one line, with a quantity. The guest raises or lowers that quantity by one; at zero the line is no longer shown. The order exists only in the browser, is discarded on refresh, and is not sent to the kitchen.
_Avoid_: Cart, basket, ticket

**Table**:
A numbered seat. It has exactly one status: ready, occupied, order placed, ready for payment, or paid.
_Avoid_: Session, check

## Relationships

- A **Menu item** belongs to exactly one **Category**.
- A **Category** has zero or more **Menu items**.
- A **Guest** has at most one **Order** at a time.
- An **Order** is made of **Menu items**. A line is shown only while its quantity is at least 1.
- An **Order** on the home page is not attached to a **Table**.
- A **Table** has exactly one status at a time.

## Example dialogue

> **Dev:** "When a **Guest** adds the same **Menu item** again, do we start a second **Order**?"
> **Domain expert:** "No. There is one **Order**, and that item's quantity goes up. Refresh the page and the **Order** is gone. Nothing is sent to the kitchen. A **Table** is separate: its status is ready, occupied, order placed, ready for payment, or paid."

## Flagged ambiguities

- "All items" is the unfiltered menu, not a **Category**.
- "Cart" was used for the order panel. Resolved: the thing is an **Order**.
- The home page mentions a **Table** and a demo link. Resolved: the banner stays, and that page does not change a table's status. The status itself is ready, occupied, order placed, ready for payment, or paid.
- Drinks is a **Category** with no **Menu items** in the current menu.
