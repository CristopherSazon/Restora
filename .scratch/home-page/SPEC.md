# Home page

Status: needs-triage

## Problem Statement

A guest opening Restora should see the same cafe home page as the live site: the greeting, the menu, and a way to build an order. Today the Django project has no menu and no page. The guest cannot browse items, filter them, or see what they have selected.

## Solution

The home page is a Django page that matches the live Restora home page. A menu catalog of categories and menu items is the source of the menu. The guest filters that menu and builds one order in the browser. The order is discarded on refresh and is not sent to the kitchen. No table session starts.

## User Stories

1. As a guest, I want to open the home page and see Restora, so that I know I am in the right cafe.
2. As a guest, I want the page title to say that this is a little goodness all day, so that the page matches the cafe I already know.
3. As a guest, I want a header with the name Restora, a way to the menu, and a way to the story, so that I can move around the page.
4. As a guest, I want the header name to return me to the top, so that I can start over without leaving the page.
5. As a guest, I want a preview badge in the header, so that I can see this is preview mode.
6. As a guest, I want an order control in the header that shows how many items are in my order, so that I can tell at a glance whether I have chosen anything.
7. As a guest, I want the header order control to say zero items when I arrive, so that I start with an empty order.
8. As a guest, I want a banner that says no table is detected and that I should scan the table QR code, so that the page looks like the live cafe even though a table session is not part of this work.
9. As a guest, I want a Try demo control on that banner, so that the page matches the live site.
10. As a guest, I want Try demo to leave me with no table, so that a demo click does not start a table session.
11. As a guest, I want a table number in the address bar to change nothing, so that an old demo link cannot attach me to a table.
12. As a guest, I want a hero that says good food, good mood, so that the page greets me the way the live site does.
13. As a guest, I want the hero to invite me to pull up a chair, so that I understand I can stay and look at the menu.
14. As a guest, I want the hero to offer a way to the menu, so that I can start browsing.
15. As a guest, I want the hero to say the food is made with love and freshly prepared, so that the tone matches the live page.
16. As a guest, I want a menu section titled so that I come hungry, so that I recognize the live menu block.
17. As a guest, I want the menu to say food is made fresh to order, so that I know items are prepared when I ask.
18. As a guest, I want filters for all items, breakfast, lunch, coffee, drinks, and pastries, so that I can narrow the menu the way the live page does.
19. As a guest, I want all items selected when I arrive, so that I see the whole menu first.
20. As a guest, I want the menu heading and the item count to follow the filter I choose, so that I know what I am looking at.
21. As a guest, I want the unfiltered menu to say it is freshly made and ready to enjoy, and to count sixteen items, so that the full menu matches the live catalog.
22. As a guest, I want each menu item to show its photo, name, description, and price in US dollars with cents, so that I can choose from the real menu.
23. As a guest, I want Avocado Toast, Berry Pancakes, Breakfast Bun, and Cafe Latte to show their badges, so that the highlighted items match the live menu.
24. As a guest, I want items without a badge to show no badge, so that Flat White and the lunch items are not labeled as something they are not.
25. As a guest, I want breakfast to show only Avocado Toast, Berry Pancakes, and Breakfast Bun, so that the breakfast filter is honest.
26. As a guest, I want coffee to show only Cafe Latte and Flat White, so that the coffee filter is honest.
27. As a guest, I want pastries to show only Maple Pancakes, so that the pastry filter is honest.
28. As a guest, I want lunch to show the ten lunch items, so that the lunch filter is honest.
29. As a guest, I want drinks to show an empty menu and a count of zero, so that the drinks filter exists even though nothing is in that category yet.
30. As a guest, I want the item count to say "item" for one item and "items" otherwise, so that the count reads naturally.
31. As a guest, I want to add a menu item to my order from its card, so that I can start an order.
32. As a guest, I want adding the same menu item again to raise its quantity by one, so that two lattes are one line and not two lines.
33. As a guest, I want the header count to be the sum of quantities, so that two lattes count as two items.
34. As a guest, I want to open my order and see the title Your order, so that I know the panel is mine.
35. As a guest, I want the open order to say preview mode and that no table is selected, so that I do not think the order is attached to a seat.
36. As a guest, I want an empty order to say it is empty and point me back to the menu, so that I know what to do next.
37. As a guest, I want each order line to show the photo, name, unit price, and quantity, so that I can check what I selected.
38. As a guest, I want to add one or remove one of a line from the order panel, so that I can change the quantity without going back to the card.
39. As a guest, I want a line to disappear when its quantity reaches zero, so that I am not looking at an item I no longer want.
40. As a guest, I want a subtotal of the unit price times quantity across the lines, so that I can see what the order comes to.
41. As a guest, I want the order to say that this is a sample menu and that nothing will be sent to the kitchen, so that I do not expect the cafe to receive it.
42. As a guest, I want the control that would send the order to stay disabled and to say ordering is unavailable, so that I cannot place the order.
43. As a guest, I want to close the order panel, so that I can return to the menu without losing the order.
44. As a guest, I want a view-your-order bar with the item count and the subtotal while the panel is closed and the order is not empty, so that the total stays in reach.
45. As a guest, I want that bar to open the order, so that I do not have to hunt for the header control.
46. As a guest, I want the view-your-order bar to hide while the order panel is open, so that it does not cover the panel.
47. As a guest, I want the view-your-order bar to hide when the order is empty, so that it only appears once I have chosen something.
48. As a guest, I want a refresh to clear my order, so that the order does not outlive this visit to the page.
49. As a guest, I want filtering the menu to leave my order as it is, so that looking at coffee does not drop the lunch item I already added.
50. As a guest, I want the story at the bottom to say that good moments are made around a table, so that the page ends the way the live site does.
51. As a guest, I want a way back to the top from the story, so that I can return to the menu.
52. As a guest, I want the footer to say that good food tastes better together and that prices are a sample menu in US dollars, so that the fine print matches the live page.
53. As a guest, I want menu photos to load from this app, so that the page still looks right when the live host is down.
54. As a guest, I want Cafe Latte and Flat White to share the coffee photo, and Berry Pancakes and Maple Pancakes to share the pancakes photo, so that the pictures match the live menu rather than invented ones.
55. As a guest, I want Avocado Toast to use the cafe table photo, so that its picture matches the live menu.
56. As a guest, I want the page to be readable on a phone and on a wide screen, so that the layout follows the live page in both cases.
57. As a guest, I want prices such as $13.50 and $4.75 to show cents, and whole dollar prices to show two decimal places, so that every price has the same shape.

## Implementation Decisions

- One menu app, inside an apps folder, owns the menu catalog and the home page. The order is not a model.
- The menu catalog is the testable source of categories and menu items. Its interface returns the categories in filter order, including categories with no items, and the menu items for the whole menu or for one category, in display order.
- A category has a name and a position in the filter list. The categories are Breakfast, Lunch, Coffee, Drinks, and Pastries, in that order. All items is the unfiltered menu, not a category.
- A menu item has a name, a description, a price in US dollars, a photo, exactly one category, a display order, and an optional badge. It does not have a separate featured flag. The live data has that flag, and the home page does not show it.
- Prices are decimal dollar amounts. The page shows them with a dollar sign and two decimal places.
- The catalog is seeded with the live menu below. Display order is the number in the first column, including the gap after 6. Drinks is seeded with no menu items.

| Order | Category | Price | Badge | Name |
|---|---|---|---|---|
| 1 | Breakfast | 14.00 | BESTSELLER | Avocado Toast |
| 2 | Breakfast | 13.50 | A LITTLE SWEET | Berry Pancakes |
| 3 | Breakfast | 12.00 | HOUSE FAVORITE | Breakfast Bun |
| 4 | Coffee | 5.00 | BARISTA FAVORITE | Cafe Latte |
| 5 | Coffee | 4.75 | | Flat White |
| 6 | Pastries | 11.00 | | Maple Pancakes |
| 10 | Lunch | 16.00 | | Chicken Avocado Sandwich |
| 11 | Lunch | 15.00 | | Mediterranean Grain Bowl |
| 12 | Lunch | 14.00 | | Tomato Mozzarella Panini |
| 13 | Lunch | 16.00 | | Chicken Caesar Salad |
| 14 | Lunch | 18.00 | | Mushroom Swiss Burger |
| 15 | Lunch | 19.00 | | Salmon Grain Bowl |
| 16 | Lunch | 14.00 | | Roasted Vegetable Wrap |
| 17 | Lunch | 15.00 | | Tomato Soup & Grilled Cheese |
| 18 | Lunch | 16.00 | | Pesto Pasta |
| 19 | Lunch | 15.00 | | Falafel Salad |

- Descriptions match the live menu. Avocado Toast is smashed avocado, poached eggs, chili flakes, and sourdough. Berry Pancakes are fluffy pancakes, seasonal berries, and maple syrup. Breakfast Bun is a free-range egg, melted cheese, and greens on brioche. Cafe Latte is the signature espresso with silky steamed milk. Flat White is a double espresso with velvety microfoam. Maple Pancakes are a golden stack with real maple syrup. Chicken Avocado Sandwich is grilled chicken, avocado, tomato, and greens on toasted sourdough. Mediterranean Grain Bowl is quinoa, chickpeas, cucumber, feta, and hummus. Tomato Mozzarella Panini is melted mozzarella, tomato, and basil on grilled sourdough. Chicken Caesar Salad is grilled chicken, crisp romaine, parmesan, and croutons. Mushroom Swiss Burger is a beef patty, sautéed mushrooms, and Swiss cheese with fries. Salmon Grain Bowl is seared salmon, quinoa, avocado, and greens with sesame dressing. Roasted Vegetable Wrap is roasted vegetables, greens, and hummus in a soft tortilla. Tomato Soup & Grilled Cheese is creamy tomato soup with a golden grilled cheese. Pesto Pasta is pasta in basil pesto with cherry tomatoes and parmesan. Falafel Salad is crispy falafel, fresh greens, and vegetables with tahini.
- Photos are the live files, saved in this app and served by Django. Avocado Toast uses the cafe table photo. Berry Pancakes and Maple Pancakes share the pancakes photo. Breakfast Bun uses the breakfast photo. Cafe Latte and Flat White share the coffee photo. Each lunch item uses its own photo.
- The home page is a Django template and this project's own CSS. There is no frontend framework and no utility-CSS build. A small browser script filters the menu and keeps the order.
- The order lives only in memory on the page. It is one line per menu item. Adding or removing changes that line's quantity by one. A quantity of zero removes the line from view. Refresh clears the order. The order is not written to the database, to local storage, or to session storage.
- The order panel matches the live panel: the eyebrow "A little something for you", the title "Your order", a close control, the line "Preview mode · No table selected", the empty copy "Your order is empty" and "Find something delicious on the menu", a subtotal when there is at least one line, the sentence that this is a sample menu and no order will be sent to the kitchen, and a disabled control labeled "Ordering unavailable".
- While the panel is closed and the order is not empty, a bar reads "View your order" with the count and the subtotal and opens the panel.
- The table banner always shows that no table is detected. Try demo stays visible and does not start a session. A table query on the home page is ignored.
- The rest of the visible copy matches the live page, including the hero, the menu introduction, the story ("Good moments are made around a table."), and the footer ("Good food tastes better together." and "Sample menu · Prices shown in USD").

## Testing Decisions

- A good test checks behavior from the outside. Catalog tests call the catalog and assert the categories, items, prices, badges, and display order it returns. Home page tests request the page and assert the copy, items, prices, filters, table banner, and order chrome in the response. Tests do not assert private helpers or the internal structure of the order script.
- The menu catalog is tested. That includes the five categories in filter order, Drinks with no items, sixteen menu items, one category per item, the seeded prices and badges, and display order. Asking for one category returns only that category's items. The unfiltered menu returns all sixteen.
- The home page is tested. The first response contains the hero, the sixteen items with formatted prices, the badges, every filter including Drinks, the no-table banner, and the order control at zero items. A request that includes a table number still says that no table is detected.
- The browser order is not given its own test runner. Adding a line, changing quantity, the subtotal, and clearing on refresh are specified above and are not part of the automated suite for this spec.
- There is no prior test suite in this project. These will be the first tests.

## Out of Scope

- Starting a table session, honoring a table query, or changing the banner when a table is present.
- Saving the order, restoring it after refresh, or sending it to the kitchen.
- Accounts, payment, and any page other than the home page.
- Staff screens for editing the menu. The menu arrives through the seed.
- A JavaScript test runner, a frontend framework, and a utility-CSS build.
- Hotlinking photos from the live host.

## Further Notes

- The domain words are Guest, Menu item, Category, Order, and Table, as in the glossary at the project root. All items is not a category. The order is not a cart.
- No architecture decision record. Keeping the order in the browser is easy to replace later with a saved order.
- The live page this spec follows is https://restora-orpin.vercel.app/.
- Cafe Latte and Flat White sharing a photo, and the two pancake items sharing a photo, is intentional. It is how the live menu is published.
