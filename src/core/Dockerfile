FROM mcr.microsoft.com/dotnet/sdk:10.0 AS build
WORKDIR /src
COPY Banking.Core.csproj ./
RUN dotnet restore Banking.Core.csproj
COPY Program.cs ./
COPY Inquiry/ ./Inquiry/
RUN dotnet publish Banking.Core.csproj --configuration Release --no-restore --output /app/publish /p:UseAppHost=false

FROM mcr.microsoft.com/dotnet/aspnet:10.0 AS runtime
WORKDIR /app
COPY --from=build /app/publish ./
ENV ASPNETCORE_HTTP_PORTS=8080
EXPOSE 8080
USER $APP_UID
ENTRYPOINT ["dotnet", "Banking.Core.dll"]
