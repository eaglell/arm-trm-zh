##### ​J1.4.862 TTWState

##### J1.4.862 TTWState

<div>

    // TTWState
    // ========
    // Translation table walk state
    type TTWState of record {
        istable : boolean,
        level : integer,
        baseaddress : FullAddress,
        contiguous : bit,
        s1assured : boolean,  // Stage 1 Assured Translation Property
        s2assuredonly : bit,  // Stage 2 AssuredOnly attribute
        disch : bit,          // Stage 1 Disable Contiguous Hint
        nG : bit,
        guardedpage : bit,
        sdftype : SDFType,    // AArch32 Short-descriptor format walk only
        domain : bits(4),     // AArch32 Short-descriptor format walk only
        memattrs : MemoryAttributes,
        permissions : Permissions
    };

</div>
