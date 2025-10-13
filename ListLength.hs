-- |
-- Module      : ListLength
-- Description : Calculate the length of a list using recursion.
module ListLength where

-- | Calculate the length of a list using recursion.
-- This function pattern matches on the list constructor.
-- An empty list has length 0.
-- A non-empty list has length 1 plus the length of its tail.
myLength :: [a] -> Int
myLength []     = 0
myLength (x:xs) = 1 + myLength xs
