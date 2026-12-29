import unittest

from decorator import Brackets, MaskDigits, Numbered, Plain, Wrapper


class Basic(unittest.TestCase):
    def test_wrap(self):
        self.assertEqual(Brackets(Plain()).render("A"), "[A]")

    def test_stack(self):
        self.assertEqual(Brackets(Brackets(Plain())).render("A"), "[[A]]")

    def test_wrapper_delegates_render(self):
        inner = Brackets(Plain())
        wrapper = Wrapper(inner)

        self.assertEqual(wrapper.render("A"), "[A]")


class Advanced(unittest.TestCase):
    def test_preserve_number(self):
        view = MaskDigits(Numbered(Plain(), 7))
        self.assertEqual(view.render("Lỗi 42"), "#7 Lỗi **")

    def test_hide_number(self):
        view = Numbered(MaskDigits(Plain()), 7)
        self.assertEqual(view.render("Lỗi 42"), "#* Lỗi **")

    def test_original_unchanged(self):
        base = Plain()
        MaskDigits(base).render("42")
        self.assertEqual(base.render("42"), "42")
