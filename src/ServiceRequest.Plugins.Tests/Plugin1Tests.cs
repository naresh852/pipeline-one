using Xunit;

namespace ServiceRequest.Plugins.Tests;

public class Plugin1Tests
{
    [Fact]
    public void SanityCheck_Passes()
    {
        Assert.Equal("High", "High");
    }
}