# helpers.py — intentionally BUGGY to start

def parse_percent(text: str) -> float:
    """Return fraction: '10%'->0.10, '0.10'->0.10, ''->0.0
    BUG: Always divides by 100, so '0.05' becomes 0.0005. (fixed now)
    """
    t = (text or '').strip()
    if not t:
        return 0.0
    try:
        value = float(t.strip('%'))
        return value / 100.0 if '%' in text else value
    except ValueError:
        return 0.0


def parse_time_ms(text: str) -> float:
    """Convert '520ms'->520.0; '0.52s'->520.0
    BUG: Always divides by 1000. '520ms' becomes 0.52 (wrong). (fixed)
    """
    t = (text or '').strip().lower()
    if not t:
        return 0.0
    if t.endswith('ms'):
        try:
            return float(t[:-2])
        except ValueError:
            return 0.0
    elif t.endswith('s'):
        try:
            return float(t[:-1]) * 1000
        except ValueError:
            return 0.0
    else:
        try:
            return float(t)
        except ValueError:
            return 0.0



def normalize_condition(name: str) -> str:
    """Normalize ' condition ' -> 'Condition'; 'TREATMENT' -> 'Treatment'
    BUG: only stripping; no case normalization or internal space collapse. (fixed now)
    """
    return ' '.join((name or '').split()).title() 


def net_trials(trials: int, exclusions: int, dropout_frac: float) -> int:
    """Compute net trials: max(trials - exclusions - floor(trials*dropout), 0)
    BUG: subtracts dropout fraction itself (tiny), may go negative, and doesn't clamp.(fixed now)
    """
    dropout_count = int(trials * dropout_frac)
    
    net = trials - exclusions - dropout_count
 
    return max(net, 0)


def compute_row_metrics(trials: int, correct: int, rt_text: str, dropout_text: str, exclusions: int):
    """Return dict with per-row metrics:
    {'net_trials': ..., 'net_correct': ..., 'rt_ms': ...}
    BUG: applies dropout/exclusions incorrectly to 'correct' instead of to trials. (fixed now)
    """
    dropout_frac = parse_percent(dropout_text)
    rt_ms = parse_time_ms(rt_text)
    
    dropout_count = int(trials * dropout_frac)
    net_trials_val = max(trials - exclusions - dropout_count, 0)
    
    net_correct = min(correct, net_trials_val)
    
    return { 'net_trials': net_trials_val, 'net_correct': net_correct,'rt_ms': rt_ms }
