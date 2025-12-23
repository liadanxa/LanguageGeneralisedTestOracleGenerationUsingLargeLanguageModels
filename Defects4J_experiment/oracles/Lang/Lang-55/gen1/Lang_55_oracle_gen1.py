# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
# from jpype.types import JDouble, JInt, JLong  # uncomment if you need primitives
from jpype import JClass                        # needed to call the Java method


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.IllegalStateException": "StopWatch is not running, cannot stop.",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE A (instance, void overload) ---
    return receiver_or_class.stop()


def oracle_stop(receiver_or_class, *args, **kwargs):
    '''
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    '''


    # (optional) LLM-FILL: tiny pre-state reads used by your rules (sizes, flags, fields)
    initial_time = receiver_or_class.getTime()  # Get initial time before stopping


    try:
        CALL_MUT(receiver_or_class, *args, **kwargs)
        final_time = receiver_or_class.getTime()  # Get time after stopping


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)


        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        # (Not needed: bug is defined purely by IllegalStateException regardless of args)


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # If the stopwatch was not running, the stop method should not change the time.
    # *** Manual post-processing: too strict
    # if receiver_or_class.runningState != "STATE_RUNNING" and receiver_or_class.runningState != "STATE_SUSPENDED":
    #     return "FAILING", "Stop called when stopwatch is not running or suspended.", {"initial_time": initial_time, "final_time": final_time}

    # If the stopwatch was running or suspended, the time should not increase after stop.
    if final_time > initial_time:
        return "FAILING", "Time increased after stop call, which is incorrect.", {"initial_time": initial_time, "final_time": final_time}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # No additional pass checks needed; absence of exceptions and correct time behavior implies passing.


    # Default: behaved as expected
    return "PASSING", "OK", {"initial_time": initial_time, "final_time": final_time}
# ==============================================================================