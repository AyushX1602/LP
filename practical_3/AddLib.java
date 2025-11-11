/*
 * Java Native Interface (JNI) Example
 * 
 * Commands to compile and run:
 * 1. javac -h . AddLib.java          // Compile Java and generate JNI header
 * 2. Compile C code to DLL:
 *    - Windows: gcc -shared -I"$JAVA_HOME/include" -I"$JAVA_HOME/include/win32" addlib.c -o addlib.dll
 *    - Linux:   gcc -shared -fPIC -I"$JAVA_HOME/include" -I"$JAVA_HOME/include/linux" addlib.c -o libaddlib.so
 * 3. java --enable-native-access=ALL-UNNAMED -Djava.library.path=. AddLib
 * 
 * Note: Ensure C compiler architecture matches Java (32-bit or 64-bit)
 */

// AddLib.java
public class AddLib {
    static { System.loadLibrary("addlib"); } // loads addlib.dll (Windows) or libaddlib.so (Linux)

    // native method declaration
    public native int add(int a, int b);

    // test
    public static void main(String[] args) {
        AddLib lib = new AddLib();
        int r = lib.add(5, 7);
        System.out.println("5 + 7 = " + r);
    }
}
