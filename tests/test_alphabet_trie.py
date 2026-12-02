"""Tests for the alphabet_trie module."""

import unittest

from sputter import alphabet_trie


class AlphabetTrieTestCase(unittest.TestCase):
    """Tests for the alphabet_trie module."""

    def test_alphabet_trie(self):
        """Tests the AlphabetTrieNode class."""
        root = alphabet_trie.AlphabetTrieNode()
        assert root.subtrie("ONE") is None

        root.insert("ONE", 1.0)
        one = root.subtrie("ONE")
        assert one is not None
        assert one.value == 1.0
        assert one.min_descendant_value == 1.0
        assert one.max_descendant_value == 1.0

        node = root.subtrie("O")
        assert isinstance(node, alphabet_trie.AlphabetTrieNode)
        assert node.value is None
        assert node.min_descendant_value == 1.0
        assert node.max_descendant_value == 1.0
        ne = node.subtrie("NE")
        assert ne is not None
        assert ne.value == 1.0

        node = node.subtrie("N")
        assert isinstance(node, alphabet_trie.AlphabetTrieNode)
        assert node.value is None
        assert node.min_descendant_value == 1.0
        assert node.max_descendant_value == 1.0
        e = node.subtrie("E")
        assert e is not None
        assert e.value == 1.0

        root.insert("TWO", 2.0)
        root.insert("THREE", 3.0)

        node = root.subtrie("T")
        assert node is not None
        assert node.value is None
        assert node.min_descendant_value == 2.0
        assert node.max_descendant_value == 3.0
        assert node.subtrie("ONE") is None
        assert node.subtrie("NE") is None
        w = node.subtrie("W")
        assert w is not None
        assert w.min_descendant_value == 2.0
        assert w.max_descendant_value == 2.0
        wo = node.subtrie("WO")
        assert wo is not None
        assert wo.value == 2.0
        h = node.subtrie("H")
        assert h is not None
        assert h.min_descendant_value == 3.0
        assert h.max_descendant_value == 3.0
        hree = node.subtrie("HREE")
        assert hree is not None
        assert hree.value == 3.0
