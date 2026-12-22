// CLI probe. Keep the returned SingingStem in memory in a real host.
using System;
using System.IO;

public static class CheckStemEdit
{
    public static int Main(string[] args)
    {
        try
        {
            var stem = new SingingStem(args[0],args[1]).Apply(null,args[2]);
            for (int i=3; i<args.Length; i+=3)
            {
                var patch = args[i]=="-" ? null : new SingingStem(args[i],args[i+1]);
                stem = stem.Apply(patch,args[i+2]);
            }
            var block = new float[stem.FrameCount];
            if (stem.Read(stem.StartFrame,block,0,block.Length)!=block.Length) return 2;
            using (var writer = new BinaryWriter(Console.OpenStandardOutput()))
                foreach (float sample in block) writer.Write(sample);
            return 0;
        }
        catch (Exception e) { Console.Error.WriteLine(e.Message); return 1; }
    }
}
