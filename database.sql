BEGIN TRANSACTION;
CREATE TABLE menu_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            price REAL NOT NULL,
            image_url TEXT,
            category TEXT
        );
INSERT INTO "menu_items" VALUES(1,'Margherita Pizza','Classic cheese and tomato pizza with basil.',12.99,'/static/images/item_1.jpg','Pizza');
INSERT INTO "menu_items" VALUES(2,'Pepperoni Pizza','Spicy pepperoni slices on mozzarella cheese.',14.99,'/static/images/item_2.jpg','Pizza');
INSERT INTO "menu_items" VALUES(3,'Cheeseburger','Juicy beef patty with sharp cheddar cheese and lettuce.',9.99,'/static/images/item_3.jpg','Burger');
INSERT INTO "menu_items" VALUES(4,'Caesar Salad','Crisp romaine lettuce with parmesan and croutons.',7.99,'/static/images/item_4.jpg','Salad');
INSERT INTO "menu_items" VALUES(5,'Spaghetti Carbonara','Creamy pasta with bacon and egg yolk.',13.99,'/static/images/item_5.jpg','Pasta');
INSERT INTO "menu_items" VALUES(6,'Chocolate Lava Cake','Warm chocolate cake with a gooey center.',6.99,'/static/images/item_6.jpg','Dessert');
CREATE TABLE order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER,
            menu_item_id INTEGER,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders (id),
            FOREIGN KEY (menu_item_id) REFERENCES menu_items (id)
        );
INSERT INTO "order_items" VALUES(1,1,1,2,12.99);
INSERT INTO "order_items" VALUES(2,2,1,1,12.99);
INSERT INTO "order_items" VALUES(3,2,2,1,14.99);
INSERT INTO "order_items" VALUES(4,3,1,2,12.99);
INSERT INTO "order_items" VALUES(5,4,1,1,12.99);
INSERT INTO "order_items" VALUES(6,4,2,1,14.99);
INSERT INTO "order_items" VALUES(7,4,3,1,9.99);
INSERT INTO "order_items" VALUES(8,5,2,1,14.99);
CREATE TABLE orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            order_date DATETIME DEFAULT CURRENT_TIMESTAMP,
            total_amount REAL NOT NULL,
            status TEXT DEFAULT 'Pending',
            FOREIGN KEY (user_id) REFERENCES users (id)
        );
INSERT INTO "orders" VALUES(1,4,'2026-03-15 16:16:11',25.98,'Pending');
INSERT INTO "orders" VALUES(2,4,'2026-03-15 16:18:36',27.98,'Pending');
INSERT INTO "orders" VALUES(3,2,'2026-03-15 16:32:15',25.98,'Pending');
INSERT INTO "orders" VALUES(4,4,'2026-03-15 16:35:04',37.97,'Pending');
INSERT INTO "orders" VALUES(5,6,'2026-03-21 18:27:54',14.99,'Pending');
CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            email TEXT,
            role TEXT DEFAULT 'customer'
        );
INSERT INTO "users" VALUES(1,'admin','admin123',NULL,'admin');
INSERT INTO "users" VALUES(2,'johndoe','password',NULL,'customer');
INSERT INTO "users" VALUES(3,'shalu','password','shali@gmail.com','customer');
INSERT INTO "users" VALUES(4,'shaluc','password','shalu3@gmail.com','customer');
INSERT INTO "users" VALUES(6,'saju','shalu123','saju@gmail.com','customer');
DELETE FROM "sqlite_sequence";
INSERT INTO "sqlite_sequence" VALUES('users',6);
INSERT INTO "sqlite_sequence" VALUES('menu_items',6);
INSERT INTO "sqlite_sequence" VALUES('orders',5);
INSERT INTO "sqlite_sequence" VALUES('order_items',8);
COMMIT;