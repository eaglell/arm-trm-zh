##### ​G6.2.2 The virtual counter

##### G6.2.2 The virtual counter

An implementation of the Generic Timer always includes a virtual counter, that indicates virtual time.

The virtual counter contains the value of the physical counter minus a 64-bit virtual offset. When executing in a Non-secure EL1 or EL0 mode, the virtual offset value relates to the current virtual machine.

The <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-26-CNTVOFF--Counter-timer-Virtual-Offset-register?lang=en#reg_aarch32_cntvoff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-26-CNTVOFF--Counter-timer-Virtual-Offset-register?lang=en#reg_aarch32_cntvoff">CNTVOFF</a> register contains the virtual offset, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G6-The-Generic-Timer-in-AArch32-state/-G6-2-The-AArch32-view-of-the-Generic-Timer/-G6-2-2-The-virtual-counter?lang=en#babbjcgg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G6-The-Generic-Timer-in-AArch32-state/-G6-2-The-AArch32-view-of-the-Generic-Timer/-G6-2-2-The-virtual-counter?lang=en#babbjcgg">The virtual offset register</a>.

The <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct">CNTVCT</a> register holds the current virtual counter value.

Reads of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct">CNTVCT</a> can occur speculatively and out of order relative to other instructions executed on the same PE.

###### G6.2.2.1 The self-synchronized view of the virtual counter

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_ecv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_ecv">FEAT_ECV</a> is implemented, an alternative way to read the virtual counter is supported. The <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-25-CNTVCTSS--Counter-timer-Self-Synchronized-Virtual-Count-register?lang=en#reg_aarch32_cntvctss" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-25-CNTVCTSS--Counter-timer-Self-Synchronized-Virtual-Count-register?lang=en#reg_aarch32_cntvctss">CNTVCTSS</a> register is a non-speculative view of the virtual counter, as seen from the Exception level that <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-25-CNTVCTSS--Counter-timer-Self-Synchronized-Virtual-Count-register?lang=en#reg_aarch32_cntvctss" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-25-CNTVCTSS--Counter-timer-Self-Synchronized-Virtual-Count-register?lang=en#reg_aarch32_cntvctss">CNTVCTSS</a> is read from.

Accesses to the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-25-CNTVCTSS--Counter-timer-Self-Synchronized-Virtual-Count-register?lang=en#reg_aarch32_cntvctss" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-25-CNTVCTSS--Counter-timer-Self-Synchronized-Virtual-Count-register?lang=en#reg_aarch32_cntvctss">CNTVCTSS</a> are subject to the same traps as accesses to the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct">CNTVCT</a>.

Reads of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct">CNTVCT</a> occur in program order relative to reads of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct">CNTVCT</a> or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-25-CNTVCTSS--Counter-timer-Self-Synchronized-Virtual-Count-register?lang=en#reg_aarch32_cntvctss" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-25-CNTVCTSS--Counter-timer-Self-Synchronized-Virtual-Count-register?lang=en#reg_aarch32_cntvctss">CNTVCTSS</a>.

Reads of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-25-CNTVCTSS--Counter-timer-Self-Synchronized-Virtual-Count-register?lang=en#reg_aarch32_cntvctss" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-25-CNTVCTSS--Counter-timer-Self-Synchronized-Virtual-Count-register?lang=en#reg_aarch32_cntvctss">CNTVCTSS</a> occur in program order relative to reads of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct">CNTVCT</a> or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-25-CNTVCTSS--Counter-timer-Self-Synchronized-Virtual-Count-register?lang=en#reg_aarch32_cntvctss" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-25-CNTVCTSS--Counter-timer-Self-Synchronized-Virtual-Count-register?lang=en#reg_aarch32_cntvctss">CNTVCTSS</a>.

> <span class="documents-figcap"> Example G6-3 Ensuring reads of virtual counter occur after signal read from memory </span>
>
> <div>
>
> </div>
>
> If a read from memory is used to obtain a signal from another agent that indicates that <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct">CNTVCT</a> must be read, an `ISB` is used to ensure that the read of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct">CNTVCT</a> occurs after the signal has been read from memory, as shown in the following code sequence:
>
>     loop                  ; polling for some communication to indicate a requirement to
>                           ; read the timer
>         LDR R1, [R2]
>         CMP R1, #1        ; has had the value 1 written to it
>         BNE loop
>         ISB               ; without this the CNTVCT could be read before the memory
>                           ; location in [R2]
>         MRC R1, CNTVCT
>
> When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_ecv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_ecv">FEAT_ECV</a> is implemented, an access to <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-25-CNTVCTSS--Counter-timer-Self-Synchronized-Virtual-Count-register?lang=en#reg_aarch32_cntvctss" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-25-CNTVCTSS--Counter-timer-Self-Synchronized-Virtual-Count-register?lang=en#reg_aarch32_cntvctss">CNTVCTSS</a> can be used in place of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct">CNTVCT</a>, which, because it cannot be accessed speculatively, allows the `ISB` to be removed. This means that the following code sequence can be used:
>
>     loop                  ; polling for some communication to indicate a requirement to
>                           ; read the timer
>         LDR R1, [R2]
>         CMP R1, #1        ; has had the value 1 written to it
>         BNE loop
>         MRC R1, CNTVCTSS
>
> Similarly where a read of the virtual counter is required to take place after the completion of all loads and stores appearing in program order before the read of the counter, then the following two sequences can be used:
>
>       ...                 ; earlier loads and stores
>         DSB               ; completes earlier loads and stores
>         ISB               ; without this the CNTVCT could be read before the completion
>                           ; of the earlier loads and stores
>         MRC R1, CNTVCT
>
> Or, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_ecv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_ecv">FEAT_ECV</a> is implemented:
>
>       ...                   ; earlier loads and stores
>         DSB                 ; completes earlier loads and stores
>         MRC R1, CNTVCTSS

Neither view of the virtual counter ensures that:

- Context changes occurring in program order before the read of the counter have been synchronized.

- Accesses to memory appearing in program order after the read of the counter are executed before the counter has been read.

Where there is a <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-6-Dependency-relations?lang=en#mm_dependency_through_registers_and_memory" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-6-Dependency-relations?lang=en#mm_dependency_through_registers_and_memory">Dependency through registers and memory</a> from the read of the virtual counter to a Register effect generated by a read or write, the read or write will be executed after the read of the counter.

> <span class="documents-figcap"> Example G6-4 Ensuring reads of virtual counter occur after previous memory accesses </span>
>
> <div>
>
> </div>
>
> To ensure that all previous memory accesses have completed and all previous context changes have been synchronized before the read of the counter, one of the following sequences should be used:
>
>       DSB
>         ISB
>         MRC Rn, CNTVCT{SS}    ; either view of the virtual counter has the same effect in
>                               ; this example
>
> or
>
>       DSB
>         ISB
>         CBZ Ra, next
>     next
>         ISB                   ; this ISB is not needed if the MRS is accessing CNTVCT{SS}
>         MRC Rn, CNTVCT{SS}
>
> To ensure that a memory access occurs only after a read of the counter, then either of the following sequences should be used:
>
>       MRC Rn, CNTVCT{SS}    ; either view of the virtual counter has the same effect in
>                             ; this example
>         ISB
>         LDR Ra, [Rb]        ; this load will be executed after the timer has been read
>
> or
>
>       MRC Rn, CNTVCT{SS}    ; either view of the virtual counter has the same effect in
>                             ; this example
>         EOR Rm, Rn, Rn
>         LDR Ra, [Rb]        ; this load will be executed after the counter has been read

###### G6.2.2.2 The virtual offset register

The virtual counter is a counter that has a *virtual offset* relative to the physical counter as viewed from EL2 and EL3. This virtual offset is held in the register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-26-CNTVOFF--Counter-timer-Virtual-Offset-register?lang=en#reg_aarch32_cntvoff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-26-CNTVOFF--Counter-timer-Virtual-Offset-register?lang=en#reg_aarch32_cntvoff">CNTVOFF</a>. The virtual counter value is the count compared by the EL1 virtual timer.

If EL2 is not implemented and enabled, then the virtual counter uses a fixed virtual offset of zero.
