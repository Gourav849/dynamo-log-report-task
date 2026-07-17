import json, pathlib, sys, subprocess, os
root = pathlib.Path(r'C:\Users\ADMIN\OneDrive\Desktop\Dynamo\log-report')
verifier_dir = pathlib.Path(r'C:\logs\verifier')
verifier_dir.mkdir(parents=True, exist_ok=True)

# Write an obviously incorrect report.
report_path = pathlib.Path(r'C:\app\report.json')
report_path.parent.mkdir(parents=True, exist_ok=True)
report_path.write_text(json.dumps({"total_requests": 1, "unique_ips": 1, "top_path": "/wrong"}))

# Run pytest and write reward based on exit code.
proc = subprocess.run([sys.executable, '-m', 'pytest', '-q', 'tests/test_outputs.py'], cwd=root, capture_output=True, text=True)
(verifier_dir / 'bugged_run.txt').write_text(proc.stdout + proc.stderr)
(verifier_dir / 'bugged_status.txt').write_text('0' if proc.returncode != 0 else '1')
print('pytest rc=', proc.returncode)
print(proc.stdout)
print(proc.stderr)
print('bugged reward=', (verifier_dir / 'bugged_status.txt').read_text())
