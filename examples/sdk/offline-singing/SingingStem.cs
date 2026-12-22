// Offline example. Load on a worker. Read into an existing host buffer.
using System;
using System.IO;
using System.Security.Cryptography;

public sealed class SingingStem
{
    readonly byte[] packet;
    public readonly long StartFrame;
    public readonly int FrameCount;
    const int Header = 88;

    public SingingStem(string path, string expectedSha256)
    {
        using (var stream = File.OpenRead(path))
        using (var reader = new BinaryReader(stream))
        {
            if (stream.Length < Header || stream.Length > Header + 64*1024*1024)
                throw new InvalidDataException("size");
            packet = reader.ReadBytes((int)stream.Length);
            if (packet.Length != stream.Length) throw new EndOfStreamException();
        }
        using (var sha = SHA256.Create())
        {
            var digest = BitConverter.ToString(sha.ComputeHash(packet)).Replace("-", "").ToLowerInvariant();
            if (digest != expectedSha256) throw new InvalidDataException("stale stem");
        }
        using (var reader = new BinaryReader(new MemoryStream(packet)))
        {
            if (System.Text.Encoding.ASCII.GetString(reader.ReadBytes(8)) != "OSTFPCM1" ||
                reader.ReadInt32() != 48000) throw new InvalidDataException("layout");
            StartFrame = reader.ReadInt64();
            FrameCount = reader.ReadInt32();
            if (FrameCount < 0 || 2L*FrameCount != packet.Length-Header ||
                StartFrame < -9007199254740991L || StartFrame > 9007199254740991L-FrameCount)
                throw new InvalidDataException("interval");
        }
    }

    // Host supplies the trusted target digest for the entire reconstructed stem.
    // Never mutate the playing buffer. An absent patch denotes exact reuse.
    public SingingStem Apply(SingingStem patch, string expectedPcmSha256)
    {
        var next = this;
        if (patch != null)
        {
            if (patch.StartFrame < StartFrame ||
                patch.StartFrame+patch.FrameCount > StartFrame+FrameCount ||
                patch.FrameCount == 0) throw new InvalidDataException("patch bounds");
            var copy = (byte[])packet.Clone();
            Buffer.BlockCopy(patch.packet,24,copy,24,64);
            Buffer.BlockCopy(patch.packet,Header,copy,Header+2*(int)(patch.StartFrame-StartFrame),
                             2*patch.FrameCount);
            next = new SingingStem(copy,StartFrame,FrameCount);
        }
        using (var sha = SHA256.Create())
        {
            var hash = sha.ComputeHash(next.packet,Header,2*FrameCount);
            if (BitConverter.ToString(hash).Replace("-", "").ToLowerInvariant()!=expectedPcmSha256)
                throw new InvalidDataException("wrong reconstructed PCM");
        }
        return next;
    }

    private SingingStem(byte[] bytes, long start, int count)
    {
        packet = bytes;
        StartFrame = start;
        FrameCount = count;
    }

    public int Read(long frame, float[] target, int offset, int count)
    {
        if (target == null || offset < 0 || count < 0 || offset > target.Length-count ||
            frame > long.MaxValue-count) throw new ArgumentOutOfRangeException();
        Array.Clear(target,offset,count);
        long first = Math.Max(frame,StartFrame);
        long end = Math.Min(frame+count,StartFrame+FrameCount);
        if (end <= first) return 0;
        int src = Header+2*(int)(first-StartFrame);
        int dst = offset+(int)(first-frame);
        for (long i=first; i<end; ++i, src+=2)
            target[dst++] = unchecked((short)(packet[src] | packet[src+1]<<8))/32768f;
        return (int)(end-first);
    }

    // CLI probe: file, trusted digest, then absoluteFrame:count pairs.
    public static int Main(string[] args)
    {
        try
        {
            var stem = new SingingStem(args[0],args[1]);
            using (var writer = new BinaryWriter(Console.OpenStandardOutput()))
            for (int j=2;j<args.Length;j++)
            {
                string spec = args[j];
                var pair = spec.Split(':');
                int n = int.Parse(pair[1]);
                if (n < 0 || n > 1048576 || pair.Length != 2) return 2;
                var block = new float[n+2];
                for (int i=0;i<block.Length;i++) block[i] = 2f;
                writer.Write(stem.Read(long.Parse(pair[0]),block,1,n));
                if (block[0]!=2f || block[n+1]!=2f) return 3;
                for (int i=1;i<=n;i++) writer.Write(block[i]);
            }
            return 0;
        }
        catch (Exception e) { Console.Error.WriteLine(e.Message); return 1; }
    }
}
