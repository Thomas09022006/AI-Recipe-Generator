DROP DATABASE IF EXISTS recipe_ai;
CREATE DATABASE recipe_ai CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE recipe_ai;

CREATE TABLE users (
  id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  name VARCHAR(120) NOT NULL,
  email VARCHAR(255) NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  UNIQUE KEY uq_users_email (email)
) ENGINE=InnoDB;

CREATE TABLE recipes (
  id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  title VARCHAR(255) NOT NULL,
  instructions TEXT NOT NULL,
  cooking_time_minutes INT UNSIGNED DEFAULT NULL,
  difficulty ENUM('easy', 'medium', 'hard') NOT NULL DEFAULT 'easy',
  calories DECIMAL(8,2) DEFAULT NULL,
  protein_g DECIMAL(8,2) DEFAULT NULL,
  carbs_g DECIMAL(8,2) DEFAULT NULL,
  fat_g DECIMAL(8,2) DEFAULT NULL,
  source VARCHAR(120) DEFAULT 'manual',
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  FULLTEXT KEY ft_recipes_title_instructions (title, instructions)
) ENGINE=InnoDB;

CREATE TABLE ingredients (
  id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  name VARCHAR(120) NOT NULL,
  normalized_name VARCHAR(120) NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  UNIQUE KEY uq_ingredients_normalized_name (normalized_name),
  KEY ix_ingredients_name (name)
) ENGINE=InnoDB;

CREATE TABLE recipe_ingredients (
  id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  recipe_id BIGINT UNSIGNED NOT NULL,
  ingredient_id BIGINT UNSIGNED NOT NULL,
  quantity VARCHAR(60) DEFAULT NULL,
  unit VARCHAR(40) DEFAULT NULL,
  note VARCHAR(255) DEFAULT NULL,
  PRIMARY KEY (id),
  UNIQUE KEY uq_recipe_ingredient (recipe_id, ingredient_id),
  KEY ix_recipe_ingredients_recipe_id (recipe_id),
  KEY ix_recipe_ingredients_ingredient_id (ingredient_id),
  CONSTRAINT fk_recipe_ingredients_recipe
    FOREIGN KEY (recipe_id) REFERENCES recipes (id)
    ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT fk_recipe_ingredients_ingredient
    FOREIGN KEY (ingredient_id) REFERENCES ingredients (id)
    ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB;

CREATE TABLE favorites (
  id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  user_id BIGINT UNSIGNED NOT NULL,
  recipe_id BIGINT UNSIGNED NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  UNIQUE KEY uq_favorites_user_recipe (user_id, recipe_id),
  KEY ix_favorites_user_id (user_id),
  KEY ix_favorites_recipe_id (recipe_id),
  CONSTRAINT fk_favorites_user
    FOREIGN KEY (user_id) REFERENCES users (id)
    ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT fk_favorites_recipe
    FOREIGN KEY (recipe_id) REFERENCES recipes (id)
    ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB;

CREATE TABLE search_history (
  id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  user_id BIGINT UNSIGNED NOT NULL,
  query_text VARCHAR(500) NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  KEY ix_search_history_user_created (user_id, created_at),
  CONSTRAINT fk_search_history_user
    FOREIGN KEY (user_id) REFERENCES users (id)
    ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB;

INSERT INTO users (id, name, email, password_hash) VALUES
  (1, 'Aarav Sharma', 'aarav@example.com', '$2b$12$samplehashforplanningonly000000000000000000000000000'),
  (2, 'Maya Patel', 'maya@example.com', '$2b$12$samplehashforplanningonly111111111111111111111111111'),
  (3, 'Nina Rao', 'nina@example.com', '$2b$12$samplehashforplanningonly222222222222222222222222222');

INSERT INTO recipes (
  id,
  title,
  instructions,
  cooking_time_minutes,
  difficulty,
  calories,
  protein_g,
  carbs_g,
  fat_g
) VALUES
  (
    1,
    'Tomato Onion Rice',
    'Rinse rice. Saute onion, tomato, garlic, and spices. Add rice and water. Simmer until fluffy.',
    30,
    'easy',
    410.00,
    8.50,
    78.00,
    7.00
  ),
  (
    2,
    'Vegetable Fried Rice',
    'Cook vegetables in hot oil. Add cooked rice, soy sauce, and pepper. Toss until evenly coated.',
    25,
    'easy',
    360.00,
    9.00,
    62.00,
    9.50
  ),
  (
    3,
    'Chickpea Tomato Curry',
    'Saute onion, ginger, garlic, and tomato. Add chickpeas and spices. Simmer until thick.',
    35,
    'medium',
    330.00,
    14.00,
    48.00,
    10.00
  ),
  (
    4,
    'Paneer Rice Bowl',
    'Pan sear paneer. Prepare spiced rice with vegetables. Serve paneer over rice with herbs.',
    40,
    'medium',
    520.00,
    22.00,
    66.00,
    19.00
  ),
  (
    5,
    'Lentil Tomato Soup',
    'Boil lentils with tomato, onion, garlic, and spices. Blend lightly and simmer before serving.',
    45,
    'easy',
    280.00,
    16.00,
    42.00,
    5.00
  );

INSERT INTO ingredients (id, name, normalized_name) VALUES
  (1, 'Rice', 'rice'),
  (2, 'Onion', 'onion'),
  (3, 'Tomato', 'tomato'),
  (4, 'Garlic', 'garlic'),
  (5, 'Mixed Vegetables', 'mixed vegetables'),
  (6, 'Soy Sauce', 'soy sauce'),
  (7, 'Chickpeas', 'chickpeas'),
  (8, 'Ginger', 'ginger'),
  (9, 'Paneer', 'paneer'),
  (10, 'Lentils', 'lentils'),
  (11, 'Cooking Oil', 'cooking oil'),
  (12, 'Spices', 'spices');

INSERT INTO recipe_ingredients (recipe_id, ingredient_id, quantity, unit, note) VALUES
  (1, 1, '1', 'cup', 'basmati or short-grain rice'),
  (1, 2, '1', 'medium', 'finely chopped'),
  (1, 3, '2', 'medium', 'chopped'),
  (1, 4, '2', 'cloves', 'minced'),
  (1, 11, '1', 'tbsp', NULL),
  (1, 12, '1', 'tsp', 'salt, chili, turmeric'),
  (2, 1, '2', 'cups', 'cooked and cooled'),
  (2, 5, '1', 'cup', 'carrot, beans, capsicum'),
  (2, 6, '1', 'tbsp', NULL),
  (2, 11, '1', 'tbsp', NULL),
  (3, 2, '1', 'medium', 'sliced'),
  (3, 3, '2', 'medium', 'pureed'),
  (3, 7, '1.5', 'cups', 'cooked'),
  (3, 8, '1', 'tsp', 'grated'),
  (3, 12, '2', 'tsp', 'curry spices'),
  (4, 1, '1', 'cup', 'cooked'),
  (4, 5, '1', 'cup', NULL),
  (4, 9, '200', 'g', 'cubed'),
  (4, 11, '1', 'tbsp', NULL),
  (4, 12, '1.5', 'tsp', NULL),
  (5, 2, '1', 'small', 'chopped'),
  (5, 3, '2', 'medium', 'chopped'),
  (5, 4, '2', 'cloves', 'minced'),
  (5, 10, '1', 'cup', 'washed'),
  (5, 12, '1', 'tsp', 'cumin, pepper, salt');

INSERT INTO favorites (user_id, recipe_id) VALUES
  (1, 1),
  (1, 3),
  (2, 2),
  (3, 5);

INSERT INTO search_history (user_id, query_text) VALUES
  (1, 'rice onion tomato'),
  (1, 'chickpeas tomato'),
  (2, 'quick fried rice'),
  (3, 'lentil soup');
