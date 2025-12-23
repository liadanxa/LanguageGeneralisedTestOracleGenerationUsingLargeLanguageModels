// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import org.apache.commons.lang.time.StopWatch;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class PassingTests {

public void test2367()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop_original();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test78()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.reset();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.split();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35161()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33630()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test27406()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch already started. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35073()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be running to suspend. 
      stopWatch0.suspend();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2618()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch has not been split. 
      stopWatch0.unsplit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17961()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch already started. 
      stopWatch1.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18747()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch0.suspend();
      stopWatch1.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch already started. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test27881()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch0.stop();
      stopWatch1.suspend();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop_original();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30133()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32290()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test643()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      long long0 = stopWatch0.getTime();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36385()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36197()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch0.stop();
      stopWatch1.suspend();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch already started. 
      stopWatch1.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35708()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test31921()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32685()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      StopWatch stopWatch1 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be running to suspend. 
      stopWatch1.suspend();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32633()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be running to suspend. 
      stopWatch0.suspend();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test26580()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.suspend();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch already started. 
      stopWatch1.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test31969()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25381()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      String string0 = stopWatch0.toString();
      stopWatch0.start();
      stopWatch0.split();
      stopWatch0.split();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be running to suspend. 
      stopWatch0.suspend();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test469()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop_original();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34422()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29137()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      String string0 = stopWatch1.toString();
      stopWatch1.start();
      stopWatch0.suspend();
      stopWatch1.stop();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30689()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be running to suspend. 
      stopWatch0.suspend();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34865()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch already started. 
      stopWatch1.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1402()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be suspended to resume. 
      stopWatch0.resume();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1110()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      long long0 = stopWatch0.getTime();
      stopWatch0.start();
      stopWatch0.split();
      stopWatch0.stop();
      long long1 = stopWatch0.getTime();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      long long0 = stopWatch0.getTime();
      stopWatch0.start();
      stopWatch0.split();
      stopWatch0.stop();
      String string0 = stopWatch0.toSplitString();
      stopWatch0.reset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be split to get the split time. 
      stopWatch0.toSplitString();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34810()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33797()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch already started. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34692()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be running to suspend. 
      stopWatch0.suspend();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34720()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4236()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      String string0 = stopWatch0.toString();
      String string1 = stopWatch0.toString();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test999()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      String string0 = stopWatch0.toString();
      String string1 = stopWatch0.toString();
      stopWatch0.stop();
      long long0 = stopWatch0.getTime();
      long long1 = stopWatch0.getTime();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be suspended to resume. 
      stopWatch0.resume();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32513()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      String string0 = stopWatch1.toString();
      stopWatch1.stop();
      stopWatch0.suspend();
      StopWatch stopWatch2 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch1.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32582()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.stop();
      stopWatch0.suspend();
      String string0 = stopWatch1.toString();
      String string1 = stopWatch1.toString();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29404()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      stopWatch1.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22481()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      String string0 = stopWatch1.toString();
      stopWatch1.stop();
      stopWatch0.suspend();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch already started. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test31663()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30356()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.stop();
      stopWatch0.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3109()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      String string0 = stopWatch0.toString();
      String string1 = stopWatch0.toString();
      stopWatch0.start();
      String string2 = stopWatch0.toString();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch0.suspend();
      stopWatch0.stop();
      StopWatch stopWatch2 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be split to get the split time. 
      stopWatch1.toSplitString();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test708()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.stop();
      stopWatch1.reset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.split();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test31888()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be running to suspend. 
      stopWatch0.suspend();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32570()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      long long0 = stopWatch0.getTime();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32354()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29362()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.reset();
      stopWatch1.start();
      stopWatch1.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch already started. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test88()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      String string0 = stopWatch0.toString();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.split();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24111()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15315()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      StopWatch stopWatch1 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be running to suspend. 
      stopWatch1.suspend();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30488()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30339()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch0.suspend();
      stopWatch1.stop();
      stopWatch0.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be running to suspend. 
      stopWatch1.suspend();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29871()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be running to suspend. 
      stopWatch0.suspend();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14_dup1()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.reset();
      stopWatch0.start();
      String string0 = stopWatch0.toString();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be suspended to resume. 
      stopWatch0.resume();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21349()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.suspend();
      stopWatch0.suspend();
      stopWatch1.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch already started. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33370()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2003()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch0.suspend();
      String string0 = stopWatch1.toString();
      stopWatch0.stop();
      long long0 = stopWatch0.getTime();
      StopWatch stopWatch2 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.split();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1063()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      String string0 = stopWatch0.toString();
      stopWatch0.stop();
      long long0 = stopWatch0.getTime();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch has not been split. 
      stopWatch0.unsplit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29069()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.stop();
      StopWatch stopWatch2 = new StopWatch();
      StopWatch stopWatch3 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch already started. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test28449()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch already started. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33812()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be running to suspend. 
      stopWatch0.suspend();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33518()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34278()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3605()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be running to suspend. 
      stopWatch0.suspend();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test827()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.split();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35539()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      stopWatch0.reset();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch0.suspend();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch already started. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34085()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch0.start();
      stopWatch0.stop();
      stopWatch1.suspend();
      StopWatch stopWatch2 = new StopWatch();
      stopWatch1.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch1.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35240()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34895()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch0.start();
      stopWatch0.stop();
      stopWatch1.suspend();
      StopWatch stopWatch2 = new StopWatch();
      stopWatch1.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test54_dup1()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      String string0 = stopWatch0.toString();
      stopWatch0.start();
      stopWatch0.split();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop_original();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12_dup2()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      long long0 = stopWatch0.getTime();
      long long1 = stopWatch0.getTime();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be split to get the split time. 
      stopWatch0.toSplitString();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34661()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      StopWatch stopWatch1 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be running to suspend. 
      stopWatch1.suspend();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34660()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be running to suspend. 
      stopWatch0.suspend();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32305()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch already started. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34345()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3484()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      String string0 = stopWatch0.toString();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be split to get the split time. 
      stopWatch0.toSplitString();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1832()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      StopWatch stopWatch1 = new StopWatch();
      String string0 = stopWatch1.toString();
      long long0 = stopWatch1.getTime();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test160()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      String string0 = stopWatch0.toString();
      long long0 = stopWatch0.getTime();
      String string1 = stopWatch0.toString();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be split to get the split time. 
      stopWatch0.toSplitString();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36756()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34469()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.stop();
      stopWatch0.suspend();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch already started. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36667()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test72()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      String string0 = stopWatch0.toString();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be split to get the split time. 
      stopWatch0.toSplitString();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30871()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.stop();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29539()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.suspend();
      stopWatch1.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch already started. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24741()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1823()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      long long0 = stopWatch0.getTime();
      long long1 = stopWatch0.getTime();
      stopWatch0.stop();
      StopWatch stopWatch1 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.split();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test166()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      long long0 = stopWatch0.getTime();
      String string0 = stopWatch0.toString();
      stopWatch0.stop();
      stopWatch0.reset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be running to suspend. 
      stopWatch0.suspend();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22634()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      String string0 = stopWatch0.toString();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      String string1 = stopWatch0.toString();
      stopWatch1.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch already started. 
      stopWatch1.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32266()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34248()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      String string0 = stopWatch0.toString();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.stop();
      stopWatch0.suspend();
      String string1 = stopWatch0.toString();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch already started. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32032()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2689()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      StopWatch stopWatch1 = new StopWatch();
      StopWatch stopWatch2 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch has not been split. 
      stopWatch2.unsplit();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4_dup1()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      stopWatch0.reset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be suspended to resume. 
      stopWatch0.resume();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35918()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be running to suspend. 
      stopWatch0.suspend();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35710()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be running to suspend. 
      stopWatch0.suspend();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32669()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35126()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34625()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be reset before being restarted. 
      stopWatch0.start();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35883()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch must be running to suspend. 
      stopWatch0.suspend();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}