##### ​J1.2.202 MemBarrierOp

##### J1.2.202 MemBarrierOp

<div>

    // MemBarrierOp
    // ============
    // Memory barrier instruction types.
    type MemBarrierOp of enumeration {
                                      MemBarrierOp_DSB,     // Data Synchronization Barrier
                                      MemBarrierOp_DMB,     // Data Memory Barrier
                                      MemBarrierOp_ISB,     // Instruction Synchronization Barrier
                                      MemBarrierOp_SSBB,    // Speculative Synchronization Barrier to VA
                                      MemBarrierOp_PSSBB,   // Speculative Synchronization Barrier to PA
                                      MemBarrierOp_SB       // Speculation Barrier
                               };

</div>
