import unittest
from promanager.basic.task import Task
from promanager.constants import UNCOMPLETED, COMPLETED, NEUTRAL


class TestTask(unittest.TestCase):
    def setUp(self) -> None:
        self.task = Task(title="Test Task",
                         description="Test Description", priority=1)

    def test_initial_values(self) -> None:
        self.assertEqual(self.task.title, "Test Task")
        self.assertEqual(self.task.description, "Test Description")
        self.assertEqual(self.task.priority, 1)
        self.assertEqual(self.task.status, UNCOMPLETED)

    def test_mark_complete(self) -> None:
        self.task.mark(True)
        self.assertEqual(self.task.status, COMPLETED)
        self.assertTrue(self.task.completed)
        self.assertFalse(self.task.uncompleted)

    def test_mark_uncomplete(self) -> None:
        self.task.mark(False)
        self.assertEqual(self.task.status, UNCOMPLETED)
        self.assertTrue(self.task.uncompleted)
        self.assertFalse(self.task.completed)

    def test_reverse_mark(self) -> None:
        self.task.reverse_mark()
        self.assertEqual(self.task.status, COMPLETED)
        self.task.reverse_mark()
        self.assertEqual(self.task.status, UNCOMPLETED)

    def test_get_status(self) -> None:
        self.assertEqual(self.task.get_status(), "uncompleted")
        self.task.mark(True)
        self.assertEqual(self.task.get_status(), "completed")

    def test_copy(self) -> None:
        task_copy = self.task.copy()
        self.assertEqual(task_copy.title, self.task.title)
        self.assertEqual(task_copy.description, self.task.description)
        self.assertEqual(task_copy.priority, self.task.priority)
        self.assertEqual(task_copy.status, self.task.status)
        self.assertNotEqual(id(task_copy), id(self.task))  # Different objects

    def test_edit(self) -> None:
        self.task.edit(title="Edited Title", priority=3)
        self.assertEqual(self.task.title, "Edited Title")
        self.assertEqual(self.task.priority, 3)
        self.assertEqual(self.task.description,
                         "Test Description")  # Unchanged
        self.task.edit(description="New Description", status=COMPLETED)
        self.assertEqual(self.task.description, "New Description")
        self.assertEqual(self.task.status, COMPLETED)

    def test_completed_property(self) -> None:
        self.assertFalse(self.task.completed)
        self.task.completed = True
        self.assertTrue(self.task.completed)

    def test_custom_property(self) -> None:
        self.assertFalse(self.task.custom)
        self.task.status = 999  # Custom status
        self.assertTrue(self.task.custom)

    def test_description_property(self) -> None:
        self.assertEqual(self.task.description, "Test Description")
        self.task.description = "Updated Description"
        self.assertEqual(self.task.description, "Updated Description")

    def test_priority_property(self) -> None:
        self.assertEqual(self.task.priority, 1)
        self.task.priority = 5
        self.assertEqual(self.task.priority, 5)

    def test_status_property(self) -> None:
        self.assertEqual(self.task.status, UNCOMPLETED)
        self.task.status = COMPLETED
        self.assertEqual(self.task.status, COMPLETED)
        self.task.status = NEUTRAL
        self.assertEqual(self.task.status, NEUTRAL)

    def test_title_property(self) -> None:
        self.assertEqual(self.task.title, "Test Task")
        self.task.title = "Updated Title"
        self.assertEqual(self.task.title, "Updated Title")

    def test_uncompleted_property(self) -> None:
        self.assertTrue(self.task.uncompleted)
        self.task.uncompleted = False
        self.assertFalse(self.task.uncompleted)

    def test_bool_conversion(self) -> None:
        self.assertFalse(bool(self.task))
        self.task.completed = True
        self.assertTrue(bool(self.task))

    def test_str_representation(self) -> None:
        str_repr = str(self.task)
        self.assertIn("Test Task", str_repr)
        self.assertIn("Test Description", str_repr)

    def test_repr_representation(self) -> None:
        repr_repr = repr(self.task)
        self.assertIn("Test Task", repr_repr)
        self.assertIn("Test Description", repr_repr)


if __name__ == '__main__':
    unittest.main()
