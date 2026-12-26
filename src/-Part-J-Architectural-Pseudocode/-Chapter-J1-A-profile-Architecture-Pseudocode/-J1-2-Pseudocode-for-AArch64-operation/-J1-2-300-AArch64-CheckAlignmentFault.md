##### ​J1.2.300
AArch64_CheckAlignmentFault

##### J1.2.300 AArch64_CheckAlignmentFault

<div>

    // AArch64_CheckAlignmentFault()
    // =============================
    // Determine whether the access is unaligned and generates an Alignment fault.
    func AArch64_CheckAlignmentFault(address : bits(64), accdesc : AccessDescriptor, aligned : boolean,
                                     size : integer{1, 2, 4, 8, 16, 32, 64}) => boolean
    begin
        if !aligned then
            if AlignmentEnforced() then
                return TRUE;
            elsif accdesc.acctype == AccessType_GCS then
                return TRUE;
            elsif accdesc.rcw then
                return TRUE;
            elsif accdesc.ls64 then
                return TRUE;
            elsif accdesc.exclusive || accdesc.atomicop then
                return !IsFeatureImplemented(FEAT_LSE2) || !AllInSCAGranule(address, size);
            end;
        end;
        if ((IsFeatureImplemented(FEAT_LSE2) &&
               !(accdesc.atomicop || accdesc.exclusive || accdesc.ls64) &&
               (accdesc.acqsc || accdesc.acqpc || accdesc.relsc)) && SCTLR_ELx().nAA == ‘0’) then
            if accdesc.lscp then
                return !AllInAlignedQuantity{64}(address, size, 16);
            elsif accdesc.ispair then
                return (!AllInAlignedQuantity{64}(address, size DIV 2, 16) ||
                          !AllInAlignedQuantity{64}(address + size DIV 2, size DIV 2, 16));
            else
                return !AllInAlignedQuantity{64}(address, size, 16);
            end;
        end;
        return FALSE;
    end;

</div>
