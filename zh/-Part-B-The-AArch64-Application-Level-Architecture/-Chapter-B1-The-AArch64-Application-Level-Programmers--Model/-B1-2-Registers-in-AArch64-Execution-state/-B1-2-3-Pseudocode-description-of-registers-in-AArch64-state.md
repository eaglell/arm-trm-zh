##### ​B1.2.3 AArch64 状态中寄存器的
伪代码描述

##### B1.2.3 AArch64 状态中寄存器的伪代码描述

AArch64 伪代码使用 getter 和 setter 访问器函数来读写在 EL0 可见的寄存器堆：

- setter 或赋值访问器，例如 “`X{width}(num) = result`”，用于寄存器写入。

- getter 或非赋值访问器，“`operand = X{width}(num)`”，用于寄存器读取。

- *num* 参数指定在所命名的寄存器堆内要访问的寄存器编号，*width* 指定寄存器访问的位宽。

- 对于通用寄存器 <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-459-X?lang=en#asl_accessor_x_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-459-X?lang=en#asl_accessor_x_3"><code>X</code></a>`{width}()` 访问器，寄存器编号 31 访问零寄存器（zero register），该寄存器读出为零并忽略写入。

- 对于其他寄存器访问器，例如 SIMD&FP 的 <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-525-V?lang=en#asl_accessor_v_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-525-V?lang=en#asl_accessor_v_2"><code>V</code></a>`{width}()` 访问器，寄存器编号没有特殊解释。

其他特殊的 AArch64 访问器包括：

- <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-458-SP?lang=en#asl_accessor_sp_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-458-SP?lang=en#asl_accessor_sp_1"><code>SP</code></a>`{width}()` 访问器没有参数，用于读写当前异常级别当前选定的 64 位栈指针。

- <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-457-PC64?lang=en#asl_func_pc64_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-457-PC64?lang=en#asl_func_pc64_0"><code>PC64</code></a>`{width}()` 访问器没有参数列表，用于读取 64 位程序计数器。

- <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-526-Vpart?lang=en#asl_accessor_vpart_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-526-Vpart?lang=en#asl_accessor_vpart_3"><code>Vpart</code></a>`{width}()` 访问器用于对 Advanced SIMD 向量寄存器执行部分读或写，使用附加的 *part* 参数选择要访问向量寄存器的哪一半。

- <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-562-Z?lang=en#asl_accessor_z_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-562-Z?lang=en#asl_accessor_z_2"><code>Z</code></a>`{width}()`、<a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-525-V?lang=en#asl_accessor_v_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-525-V?lang=en#asl_accessor_v_2"><code>V</code></a>`{width}()` 和 <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-526-Vpart?lang=en#asl_accessor_vpart_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-526-Vpart?lang=en#asl_accessor_vpart_3"><code>Vpart</code></a>`{width}()` 访问器读写同一个底层向量寄存器堆。

其他寄存器访问器按其他架构特性的需要定义。参见<a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode?lang=en#chap_pseudocode" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode?lang=en#chap_pseudocode">A-profile 架构伪代码</a>的 aarch64/functions/registers/ 各节。
