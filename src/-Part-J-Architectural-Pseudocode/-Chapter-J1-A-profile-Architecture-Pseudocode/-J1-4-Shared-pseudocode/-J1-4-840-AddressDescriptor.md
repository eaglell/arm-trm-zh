##### ​J1.4.840 AddressDescriptor

##### J1.4.840 AddressDescriptor

<div>

    // AddressDescriptor
    // =================
    // Descriptor used to access the underlying memory array.
    type AddressDescriptor of record {
        fault : FaultRecord,      // fault.statuscode indicates whether the address is valid
        memattrs : MemoryAttributes,
        paddress : FullAddress,
        s1assured : boolean,      // Stage 1 Assured Translation Property
        s2fs1mro : boolean,       // Stage 2 MRO permission for stage 1
        mecid : bits(16),         // FEAT_MEC: Memory Encryption Context ID
        vaddress : bits(64)
    };
    constant FINAL_LEVEL : integer = 3;

</div>
