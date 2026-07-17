import os, json, pathlib, subprocess, sys, shutil, textwrap

root = pathlib.Path(r'C:\Users\ADMIN\OneDrive\Desktop\Dynamo\log-report')
verifier_dir = pathlib.Path(r'C:\logs\verifier')
verifier_dir.mkdir(parents=True, exist_ok=True)

# Ensure the report path exists for the task runtime.
app_dir = pathlib.Path(r'C:\app')
app_dir.mkdir(parents=True, exist_ok=True)

# Run the solver.
solver = root / 'solution' / 'solve.py'
proc = subprocess.run([sys.executable, str(solver)], cwd=root, capture_output=True, text=True)
print('solver rc=', proc.returncode)
if proc.stdout:
    print(proc.stdout)
if proc.stderr:
    print(proc.stderr)

# Run pytest with CTRF output.
pytest_cmd = [sys.executable, '-m', 'pytest', '-q', 'tests/test_outputs.py', '--json-report', '--json-report-file=C:/logs/verifier/ctrf.json']
proc = subprocess.run(pytest_cmd, cwd=root, capture_output=True, text=True)
print('pytest rc=', proc.returncode)
if proc.stdout:
    print(proc.stdout)
if proc.stderr:
    print(proc.stderr)

# Write reward.
reward_path = verifier_dir / 'reward.txt'
reward_path.write_text('1' if proc.returncode == 0 else '0')
print('reward written to', reward_path)
print('reward content=', reward_path.read_text())

# Print a compact CTRF summary.
ctrf_path = verifier_dir / 'ctrf.json'
if ctrf_path.exists():
    data = json.loads(ctrf_path.read_text())
    results = data.get('results', {})
    print('ctrf summary', {'tests': results.get('numTotalTests'), 'passed': results.get('numPassedTests'), 'failed': results.get('numFailedTests')})
else:
    print('ctrf missing')
