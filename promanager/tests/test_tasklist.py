import unittest
from promanager.base.taskelement import TaskElement
from promanager.basic.tasklist import TaskList
from promanager.basic.task import Task
from promanager.constants import UNCOMPLETED, COMPLETED, NEUTRAL


class TestTaskListPart1(unittest.TestCase):
    def setUp(self) -> None:
        self.task1 = Task(
            title="Task 1", description="Description 1",
            priority=1, status=UNCOMPLETED)
        self.task2 = Task(
            title="Task 2", description="Description 2",
            priority=2, status=COMPLETED)
        self.task3 = Task(
            title="Task 3", description="Description 3",
            priority=3, status=NEUTRAL)
        self.tasklist = TaskList(
            self.task1, self.task2, self.task3, title="Task List")

    def test_initial_values(self) -> None:
        self.assertEqual(self.tasklist.title, "Task List")
        self.assertEqual(self.tasklist.description, "")
        self.assertEqual(self.tasklist.priority, 0)
        self.assertEqual(self.tasklist.status, NEUTRAL)
        self.assertEqual(len(self.tasklist.tasks), 3)

    def test_mark_complete(self) -> None:
        self.tasklist.mark(True)
        self.assertEqual(self.tasklist.status, COMPLETED)
        self.assertTrue(self.tasklist.completed)
        self.assertFalse(self.tasklist.uncompleted)

    def test_mark_uncomplete(self) -> None:
        self.tasklist.mark(False)
        self.assertEqual(self.tasklist.status, UNCOMPLETED)
        self.assertTrue(self.tasklist.uncompleted)
        self.assertFalse(self.tasklist.completed)

    def test_reverse_mark(self) -> None:
        self.tasklist.mark(False)  # tl.status == UNCOMPLETED
        self.tasklist.reverse_mark()
        self.assertEqual(self.tasklist.status, COMPLETED)
        self.tasklist.reverse_mark()
        self.assertEqual(self.tasklist.status, UNCOMPLETED)

    def test_get_status(self) -> None:
        self.assertEqual(self.tasklist.get_status(), "neutral")
        self.tasklist.mark(True)
        self.assertEqual(self.tasklist.get_status(), "completed")

    def test_copy(self) -> None:
        tasklist_copy = self.tasklist.copy()
        self.assertEqual(tasklist_copy.title, self.tasklist.title)
        self.assertEqual(tasklist_copy.description, self.tasklist.description)
        self.assertEqual(len(tasklist_copy.tasks), len(self.tasklist.tasks))
        self.assertNotEqual(id(tasklist_copy), id(self.tasklist))

    def test_sort(self) -> None:
        self.tasklist.sort('title')
        self.assertEqual(self.tasklist.tasks[0].title, "Task 1")
        self.tasklist.sort('title', reverse=True)
        self.assertEqual(self.tasklist.tasks[0].title, "Task 3")

    def test_randomize(self) -> None:
        # Since randomize shuffles the tasks,
        # it's hard to test for a specific order
        # So we will just ensure that it doesn't
        # throw any errors and changes the order
        original_order = self.tasklist.tasks.copy()
        self.tasklist.randomize()
        self.assertNotEqual(self.tasklist.tasks, original_order)

    def test_search(self) -> None:
        self.assertEqual(self.tasklist.search('title', 'Task 1'), 0)
        self.assertEqual(self.tasklist.search(
            'description', 'Description 2'), 1)
        self.assertEqual(self.tasklist.search('priority', 3), 2)
        self.assertEqual(self.tasklist.search('status', COMPLETED), 1)
        # TaskList itself isn't being searched
        self.assertEqual(self.tasklist.search('length', 3), -1)

    def test_filter(self) -> None:
        filtered_tasklist = self.tasklist.filter(
            status=(True, False, False, False))
        self.assertEqual(len(filtered_tasklist.tasks), 1)
        self.assertEqual(filtered_tasklist.tasks[0].title, "Task 1")

    def test_replace(self) -> None:
        self.tasklist.replace(0, 2)
        self.assertEqual(self.tasklist.tasks[0].title, "Task 3")
        self.assertEqual(self.tasklist.tasks[2].title, "Task 1")

    def test_length_property(self) -> None:
        self.assertEqual(self.tasklist.length, 3)

    def test_status_property(self) -> None:
        self.assertEqual(self.tasklist.status, NEUTRAL)
        self.tasklist.status = COMPLETED
        self.assertTrue(
            all(task.status == COMPLETED for task in self.tasklist.tasks))

    def test_tasks_property(self) -> None:
        new_tasks: list[TaskElement] = [
            Task(title="New Task 1"), Task(title="New Task 2")]
        self.tasklist.tasks = new_tasks
        self.assertEqual(self.tasklist.tasks, new_tasks)

    def test_getitem(self) -> None:
        self.assertEqual(self.tasklist[0], self.task1)

    def test_setitem(self) -> None:
        new_task = Task(title="New Task")
        self.tasklist[0] = new_task
        self.assertEqual(self.tasklist[0], new_task)

    def test_delitem(self) -> None:
        del self.tasklist[0]
        self.assertEqual(len(self.tasklist.tasks), 2)

    def test_ilshift(self) -> None:
        self.tasklist <<= 1
        self.assertEqual(self.tasklist.tasks[0], self.task3)
        self.assertEqual(self.tasklist.tasks[1], self.task1)

    def test_irshift(self) -> None:
        self.tasklist >>= 1
        self.assertEqual(self.tasklist.tasks[0], self.task2)
        self.assertEqual(self.tasklist.tasks[1], self.task3)

    def test_complex_conversion(self) -> None:
        self.assertEqual(complex(self.tasklist), complex(3))

    def test_float_conversion(self) -> None:
        self.assertEqual(float(self.tasklist), 3.0)

    def test_int_conversion(self) -> None:
        self.assertEqual(int(self.tasklist), 3)

    def test_iter(self) -> None:
        tasks = list(iter(self.tasklist))
        self.assertEqual(tasks, self.tasklist.tasks)

    def test_str_representation(self) -> None:
        str_repr = str(self.tasklist)
        self.assertIn("Task List", str_repr)
        self.assertIn("<No Description Provided>", str_repr)

    def test_call(self) -> None:
        new_task = Task(title="New Task")
        self.tasklist(new_task)
        self.assertEqual(self.tasklist.tasks[-1], new_task)

    def test_contains(self) -> None:
        self.assertIn(self.task1, self.tasklist)

    def test_len(self) -> None:
        self.assertEqual(len(self.tasklist), 3)

    def test_repr_representation(self) -> None:
        repr_repr: str = repr(self.tasklist)
        self.assertIn("Task List", repr_repr)
        self.assertIn("tasks", repr_repr)


if __name__ == '__main__':
    unittest.main()
