##### ​G1.3.5 Definitions of synchronous and
asynchronous exceptions

##### G1.3.5 Definitions of synchronous and asynchronous exceptions

An exception is described as *synchronous* if all of the following apply:

- The exception is generated as a result of direct execution or attempted execution of an instruction.

- The return address presented to the exception handler is guaranteed to indicate the instruction that caused the exception.

- The exception is precise.

An exception is described as *asynchronous* if any of the following apply:

- The exception is not generated as a result of direct execution or attempted execution of the instruction stream.

- The return address presented to the exception handler is not guaranteed to indicate the instruction that caused the exception.

- The exception is imprecise.

For more information about exceptions, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32?lang=en#cihgiebj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32?lang=en#cihgiebj">Handling exceptions that are taken to an Exception level using AArch32</a>.
