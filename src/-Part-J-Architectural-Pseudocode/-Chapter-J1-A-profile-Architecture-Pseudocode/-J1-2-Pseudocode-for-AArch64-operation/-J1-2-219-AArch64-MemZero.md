##### ​J1.2.219 AArch64_MemZero

##### J1.2.219 AArch64_MemZero

<div>

    // AArch64_MemZero()
    // =================
    func AArch64_MemZero(regval : bits(64), cachetype : CacheType)
    begin
        let size : integer{} = (if cachetype IN {CacheType_TagWrite, CacheType_TagZero}
                                then 4*(2^(UInt(DCZID_EL0().TBS)))
                                else 4*(2^(UInt(DCZID_EL0().BS))));
        assert size <= MAX_ZERO_BLOCK_SIZE;
        if IsFeatureImplemented(FEAT_MTE2) then
            assert size >= TAG_GRANULE;
        end;
        let vaddress : bits(64) = AlignDownSize{64}(regval, size);
        let accdesc : AccessDescriptor = CreateAccDescDCZero(cachetype);
        if cachetype != CacheType_Data then
            AArch64_WriteTagMem(regval, cachetype, accdesc, size);
        end;
        if cachetype IN {CacheType_Data, CacheType_Data_Tag} then
            AArch64_DataMemZero(regval, vaddress, accdesc, size);
        end;
        return;
    end;

</div>
