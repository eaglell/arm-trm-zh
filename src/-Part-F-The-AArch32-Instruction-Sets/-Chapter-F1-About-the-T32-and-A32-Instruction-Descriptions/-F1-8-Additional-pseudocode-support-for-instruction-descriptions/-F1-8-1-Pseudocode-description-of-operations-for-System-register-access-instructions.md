##### ​F1.8.1 Pseudocode description of operations
for System register access instructions

##### F1.8.1 Pseudocode description of operations for System register access instructions

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-148-AArch32-SysRegRead?lang=en#asl_func_aarch32_sysregread_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-148-AArch32-SysRegRead?lang=en#asl_func_aarch32_sysregread_3"><code>AArch32_SysRegRead</code></a>`()` function obtains the word for an `MRC` instruction from the System register.

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-149-AArch32-SysRegRead64?lang=en#asl_func_aarch32_sysregread64_4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-149-AArch32-SysRegRead64?lang=en#asl_func_aarch32_sysregread64_4"><code>AArch32_SysRegRead64</code></a>`()` function obtains the two words for an `MRRC` instruction from the System register.

> #### Note
>
> The relative significance of the two words returned is <span class="small">IMPLEMENTATION DEFINED</span>, but all uses within this Manual present the two words in the order (most significant, least significant).

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-151-AArch32-SysRegWrite?lang=en#asl_func_aarch32_sysregwrite_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-151-AArch32-SysRegWrite?lang=en#asl_func_aarch32_sysregwrite_3"><code>AArch32_SysRegWrite</code></a>`()` procedure sends the word for an `MCR` instruction to the System register.

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-152-AArch32-SysRegWrite64?lang=en#asl_func_aarch32_sysregwrite64_4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-152-AArch32-SysRegWrite64?lang=en#asl_func_aarch32_sysregwrite64_4"><code>AArch32_SysRegWrite64</code></a>`()` procedure sends the two words for an `MCRR` instruction to the System register.

> #### Note
>
> The relative significance of `word2` and `word1` is <span class="small">IMPLEMENTATION DEFINED</span>, but all uses within this Manual treat `word2` as more significant than `word1`.
