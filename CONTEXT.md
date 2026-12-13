# Restora

Restora is a cafe menu a guest browses on the home page. This context covers that menu, the guest's current order, a placed order for a table, and the staff board.

## Language

**Guest**:
A person browsing the menu and building an order, with no account.
_Avoid_: User, customer, diner

**Menu item**:
A food or drink a guest can add to an order. It has a name, description, a price in US dollars, a photo, one category, a display order, an optional badge such as BESTSELLER, and four facts: vegetarian, spicy, shrimp paste, and nuts.
_Avoid_: Product, dish, SKU

**Category**:
A grouping of menu items used to filter the menu. The set is Breakfast, Lunch, Coffee, Drinks, Pastries, and For sharing. A category may contain no items. A For sharing dish is a tray and says how many guests one tray feeds.
_Avoid_: Tag, collection, section

**Order**:
The menu items a guest has selected. On the home page, each menu item appears on at most one line and the selection stays in the browser until the guest places it. A placed order is saved for one table, with a status of received, preparing, ready, completed, or cancelled. Paying marks that order paid and sets the table to needs cleaning. Paid is not a table status.
_Avoid_: Cart, basket, ticket

**Table**:
A numbered seat. It has exactly one status: ready, occupied, order placed, or needs cleaning.
_Avoid_: Session, check

**Staff**:
A person who signs in to see the home page, every table with its status, and the board of placed orders. Staff can move an order from received through preparing and ready to completed, and can cancel it only while it is received. Staff can set a table's status and can replace every table code at close. Staff cannot place an order.
_Avoid_: Admin, user

## Relationships

- A **Menu item** belongs to exactly one **Category**.
- A **Category** has zero or more **Menu items**.
- A **Guest** has at most one **Order** at a time.
- A **Guest** can talk with Ai Server about the menu. The conversation stays on the page, and each reply uses the earlier messages. The answer uses only **Menu items** that exist. The **Guest** who can order may add those items. Other guests see the suggestion only. Adding an item can suggest one other item from the menu. A question about vegetarian, spicy, shrimp paste, or nuts gets a yes or no from those facts. If a description does not say, and the question is not one of those facts, the answer says the menu does not say.
- A **Guest** can give a budget, how many people, and limits such as vegetarian or no shrimp paste, or ask Ai Server to order on a budget. The same meal can be asked for in ordinary language. Ai Server reads the people, the budget, and the limits, and suggests **For sharing** dishes that fit, with enough trays, keeping the total at or under the budget. If no meal fits, nothing is added.
- A **Guest** can ask Ai Server to finish the order already on the page. Ai Server suggests one real **Menu item** that fills a gap: rice for the sharing trays, a drink with food, or food with a drink. The **Guest** who can order gets that item added. Other guests see the suggestion only. An empty order gets a question.
- An **Order** is made of **Menu items**. A line is shown only while its quantity is at least 1.
- A placed **Order** belongs to exactly one **Table**.
- A **Table** knows its submitted **Order** after the first one is placed, and while that order is received, preparing, or ready.
- Placing an **Order** sets that **Table** to order placed.
- A **Table** has exactly one status at a time.
- **Staff** can open the home page and can see every placed **Order** and change its status.
- **Staff** sees every **Table** on the order board and can set its status, including needs cleaning. Dragging an **Order** does not change the **Table**. The board names tables that need a waiter, are ready for payment, or need cleaning, and orders that are still received. Each order carries a note from its own lines. A short report counts what sold today, what was cancelled, what is still unpaid, and which tables need cleaning.
- A **Guest** opens a **Table** by scanning that table's code. The code is unique to the **Table**. A table number in the address does not open it. Scanning a ready **Table** sets it to occupied.
- The first **Guest** to open a **Table** can add to an **Order** and place it. Other guests at that **Table** can browse the menu only. **Staff** release that hold by setting the table ready or needs cleaning. Marking the order paid sets the table to needs cleaning.
- **Staff** can replace every table code at close. The previous codes stop opening a **Table**.
- Try demo opens a random **Table** that can take an **Order**.
- A **Guest** at a **Table** can call a waiter. The order board then shows that the **Table** needs a waiter until **Staff** clears it.
- A **Guest** at a **Table** that is order placed can say they are ready for payment. The order board shows that until **Staff** clears it. Ready for payment is not a **Table** status.
- **Staff** cannot place an **Order**.

## Example dialogue

> **Dev:** "When a **Guest** adds the same **Menu item** again, do we start a second **Order**?"
> **Domain expert:** "No. There is one **Order**, and that item's quantity goes up. Until the guest places it, refresh clears the selection. Placing saves the **Order** for that **Table** and sets the table to order placed. The kitchen is not notified."
>
> **Dev:** "When **Staff** look at the tables, can they mark one needs cleaning?"
> **Domain expert:** "Yes. They choose that **Table**'s status. Dragging an **Order** does not change the **Table**."

## Flagged ambiguities

- "All items" is the unfiltered menu, not a **Category**.
- "Cart" was used for the order panel. Resolved: the thing is an **Order**.
- The home page mentions a **Table**. Resolved: scanning that table's code shows it. A table number in the address does not. Placing an **Order** sets it to order placed. No scanned table leaves ordering unavailable. Try demo opens a random table that can take an order.
- Drinks is a **Category** with no **Menu items** in the current menu.
- "Monitor the tables" means **Staff** see every **Table** and its status, and can change that status. Dragging an **Order** still does not change the **Table**.
- The table overview dropdown lists Table ready, Occupied, and Needs cleaning. An order shows under that dropdown as Order received, Order preparing, Order ready, or, once it is completed, Order served. A paid order shows Paid on the order, and then Order served is left off. Order placed stays a table status, but it is not listed there. The guest sentence lowercases the stored status.
- "Ready for payment" is a guest signal on an order-placed **Table**, not a **Table** status.
