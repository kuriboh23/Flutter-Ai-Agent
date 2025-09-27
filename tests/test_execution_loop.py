from executor.json_execution_loop import execute_json_plan

def test_delete_file():
    sample_path = "output/test_temp/file_to_delete.txt"
    open(sample_path, "w").write("temp")
    plan = [{"action": "delete_file", "path": sample_path}]
    execute_json_plan(plan, context={})

def test_run_tests():
    plan = [{"action": "run_tests"}]
    execute_json_plan(plan, context={})

def test_move_file():
    src = "output/test_temp/from.txt"
    dst = "output/test_temp/to.txt"
    open(src, "w").write("temp")
    plan = [{"action": "move_file", "from_path": src, "to_path": dst}]
    execute_json_plan(plan, context={})