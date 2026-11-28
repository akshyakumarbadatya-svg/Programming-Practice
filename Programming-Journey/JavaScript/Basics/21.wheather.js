 function showWeather(){
        const input=require("prompt-sync")({sigint:true})

        let city = +input("Enter Your City :")
        if(city){

        }
            let api = fetch(`https://goweather.xyz/v2/weather/${city}`)

            api.then((response)=>{
                return response.json()
            }).then((data)=>{
                console.log(data);
                
            }).catch((err)=>{
                console.log(err);
                
            })
        }
        showWeather()