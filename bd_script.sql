

ALTER TABLE orders
ADD COLUMN user_name VARCHAR(50);

ALTER TABLE reviews 
ADD COLUMN product_name VARCHAR(50);

UPDATE orders
SET user_name = users.name
FROM users
WHERE orders.user_id = users.id;

UPDATE reviews
SET product_name = products.name
FROM  products
WHERE reviews.product_id = products.id;


CREATE OR REPLACE FUNCTION  update_orders_user_name()
RETURNS TRIGGER AS $$
BEGIN
SELECT users.name INTO NEW.user_name
FROM users
WHERE users.id = NEW.user_id;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER orders_change
BEFORE INSERT OR UPDATE ON orders
FOR EACH ROW
EXECUTE FUNCTION update_orders_user_name();
-- ////////////////////////////////////////////////////
CREATE OR REPLACE FUNCTION  update_reviews_product_name()
RETURNS TRIGGER AS $$
BEGIN
    SELECT products.name INTO NEW.product_name
    FROM  products
    WHERE products.id = NEW.product_id;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER update_reviews_on_product_change
BEFORE INSERT OR UPDATE ON reviews
FOR EACH ROW
EXECUTE FUNCTION update_reviews_product_name();

CREATE OR REPLACE FUNCTION update_users()
RETURNS TRIGGER AS $$
BEGIN
    UPDATE orders
    SET user_name = NEW.name
    WHERE user_id = NEW.id;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER triger_update_users
AFTER UPDATE ON users
FOR EACH ROW
EXECUTE FUNCTION update_users();


CREATE OR REPLACE FUNCTION update_products()
RETURNS TRIGGER AS $$
BEGIN
    UPDATE reviews
    SET product_name = NEW.name
    WHERE product_id = NEW.id;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER triger_update_products
AFTER UPDATE ON products
FOR EACH ROW
EXECUTE FUNCTION update_products();


SELECT id, user_name, total FROM orders
WHERE orders.created_at >= CURRENT_DATE;

SELECT rating, product_name, reviews.review_text FROM reviews
WHERE reviews.created_at >= CURRENT_DATE - INTERVAL '7 days';
