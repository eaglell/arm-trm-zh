##### ​J1.4.706 Unbounded

##### J1.4.706 Unbounded

<div>

    // Unbounded Variables
    // ===================
    // Sets the upper limit for a specific loop or function.
    constant Unbounded : integer{} = 2^128;
    config Unbounded_DiscardTransactionalWrites : integer{0..Unbounded} = Unbounded;
    config Unbounded_DescriptorUpdate : integer{0..Unbounded} = Unbounded;
    config Unbounded_semihost : integer{0..Unbounded} = Unbounded;
    config Unbounded_ParseTrace : integer{0..Unbounded} = Unbounded;
    config Unbounded_ParseExtensionPacket : integer{0..Unbounded} = Unbounded;
    config Unbounded_ULEB128 : integer{0..Unbounded} = Unbounded;
    config Unbounded_ULEB128n : integer{0..Unbounded} = Unbounded;
    config Unbounded_FloorPow2 : integer{0..Unbounded} = Unbounded;
    config Unbounded_NormalizeReal : integer{0..Unbounded} = Unbounded;

</div>
